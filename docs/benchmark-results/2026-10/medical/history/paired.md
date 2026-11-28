> 2026년 10월 측정 당시의 기록입니다. 2026-11-28 공개용 사본이며 현재 장비 상태를 뜻하지 않습니다. 원본은 수정하지 않았습니다.

# Jetson 의료 텍스트 — J4 동일 노드·문항의 세 모델 비교

**초기 8문항의 세 모델 비교를 완료했다. 전체 4대·40문항 의료 연구는 PARTIAL이다.**

이번 신규 job 30개: {'completed': 30}. native 검증15 + 본 Sweep15, 각 warmup1/측정1이다. 기존 본 Sweep9개를 재사용해 J4의3모델×8문항=24개 비교 조건을 구성했다.

## 본 측정 요약

동일한8개 질문의 기술통계다. 각 모델·문항당 독립 job1개이며, 8회 반복시험·의료 안전 인증·모델 품질 순위가 아니다.

|모델|응답수신|TTFT 중앙값 s|E2E 중앙값 s|엄격한 구조·숫자 채점 통과|형식 파싱 실패|자유 답변 검토 대기|출력 상한 잘림|
|---|---|---:|---:|---|---:|---:|---:|
|granite-3.3-2b|8/8|1.133|49.444|0/4|2|4|2|
|qwen2.5-1.5b|8/8|1.118|17.795|0/4|4|4|2|
|qwen3-4b|8/8|1.114|36.408|1/4|1|4|1|

## 같은 문항의 지연과 실제 출력 길이

각 셀은 E2E초 / 출력 재토큰화 수다. 출력 상한은 실제 생성량이 아니다.

|문항 / 출력 상한|Qwen2.5 1.5B|Qwen3 4B|Granite 2B|
|---|---:|---:|---:|
|EDU01 / 512|20.809 / 149|55.326 / 182|119.405 / 512 (capped)|
|EDU05 / 512|70.056 / 512 (capped)|47.85 / 155|69.518 / 303|
|TRI01 / 512|46.763 / 325|33.55 / 108|84.98 / 373|
|EYE04 / 512|70.554 / 512 (capped)|56.978 / 190|112.043 / 501|
|DOC01 / 256|14.78 / 91|29.656 / 88|23.43 / 101|
|DOC02 / 128|5.368 / 37|12.494 / 37|9.166 / 33|
|EVID01 / 128|5.201 / 24|7.312 / 21|16.756 / 67|
|EVID04 / 128|5.408 / 35|39.266 / 128 (capped)|29.37 / 128 (capped)|

## 조건과 해석

- 세 모델 모두 J4, source dd6cf0e, runtime fingerprint05e2c27b3bf0eff2 / llama-cpp-python0.3.20, MAXN_SUPER, clocks OFF다. source tree와 runtime identity를 각 실제 run에서 대조했다.
- B1 context4096, GPU factory argument18, threads6, batch256, C1, temperature0, top_p0.9, seed42, timeout600s. 문항별 원래 출력 상한128~512를 유지했다. 실제 GPU 배치 layer 수는 runtime이 제공하지 않아 UNKNOWN이다.
- 각 job의 native 입력 토큰·rendered token-ID hash를 검증했다. 공통 질문 원문은 동일하며 native chat template는 모델별로 유지했다. Qwen3의 공식 /no_think soft switch 외에 추가 정답 힌트는 없다.
- Qwen3 effective non-thinking은 UNKNOWN이다. 해당 run을 검증된 non-thinking 통제 표본으로 합치지 않았다.
- 출력 토큰은 llama_cpp_tokenize 재토큰화 수이며 output_tokens_exact=false다. tokenizer와 출력 길이가 달라 tokens/s만으로 모델 유용성을 순위화하지 않는다.
- 모델 실행 순서는 시간상 균형화하지 않았다. 이전 run9개를 재사용했으므로 시간대·캐시·주변 조건 변화가 남은 한계다. 각 job에서 load 후 warmup 1회와 측정 1회를 실행하고 unload했다. 지표는 warmup을 제외하며, runtime 기본 KV cache의 실제 적용값은 UNKNOWN이다.
- 24개 model-question pair는24개 독립 임상 문항이 아니다. 독립 질문은8개이며 자유 답변은 맹검 임상 검토 대기다.
- JSON 형식 오류·오답·잘림을 고치거나 좋은 결과만 남기기 위해 재실행하지 않았다. E2E/TTFT 및 요청 성공은 의학적 정답·안전성과 별개다.

## 실제 자원과 성능

|모델 / 문항|Run|TTFT s|E2E s|tokens/s|최고 온도 °C|보드 에너지 J|전력 coverage|
|---|---|---:|---:|---:|---:|---:|---:|
|qwen2.5-1.5b/DOC02|20261023_192054_bc7339|1.027|5.368|6.888|39.94|41.378|1.0|
|qwen3-4b/DOC02|20261023_193839_43627b|2.04|12.494|2.96|40.75|N/A|0.791|
|qwen3-4b/EDU01|20261023_195728_a2e2d2|1.185|55.326|3.289|43.56|484.922|1.0|
|qwen3-4b/EDU05|20261023_195542_a1d1be|1.221|47.85|3.239|42.84|421.734|1.0|
|qwen3-4b/TRI01|20261023_195918_e6e26e|1.044|33.55|3.218|43.19|290.088|1.0|
|qwen3-4b/EYE04|20261023_200040_548f28|0.968|56.978|3.334|43.88|506.513|1.0|
|qwen3-4b/DOC01|20261023_200225_4de383|1.001|29.656|2.967|43.44|262.056|1.0|
|qwen3-4b/EVID01|20261023_200509_926b39|0.994|7.312|2.869|42.62|56.547|1.0|
|qwen3-4b/EVID04|20261023_200342_4296f8|2.107|39.266|3.259|43.5|N/A|0.933|
|granite-3.3-2b/EDU01|20261023_210035_d1716b|1.307|119.405|4.288|44.41|N/A|0.979|
|granite-3.3-2b/EDU05|20261023_210319_8e8e95|1.085|69.518|4.358|44.44|611.292|1.0|
|granite-3.3-2b/TRI01|20261023_210513_8f9318|2.981|84.98|4.389|44.41|N/A|0.94|
|granite-3.3-2b/EYE04|20261023_210825_4e29d0|1.182|112.043|4.471|44.66|N/A|0.932|
|granite-3.3-2b/DOC01|20261023_205829_f855d0|1.034|23.43|4.31|42.88|N/A|0.791|
|granite-3.3-2b/DOC02|20261023_205940_48f884|1.235|9.166|3.597|41.97|73.934|1.0|
|granite-3.3-2b/EVID01|20261023_210724_caa483|1.021|16.756|3.997|43.28|146.56|1.0|
|granite-3.3-2b/EVID04|20261023_205705_4c56bd|1.067|29.37|4.357|42.53|251.179|1.0|
|qwen2.5-1.5b/EDU01|20261023_203754_9a9923|2.049|20.809|7.159|41.78|N/A|0.876|
|qwen2.5-1.5b/EDU05|20261023_203956_375cbc|1.21|70.056|7.308|42.72|594.812|1.0|
|qwen2.5-1.5b/TRI01|20261023_203231_a718c3|0.908|46.763|6.949|42.03|397.93|1.0|
|qwen2.5-1.5b/EYE04|20261023_203459_55fe91|2.234|70.554|7.256|43.19|599.672|1.0|
|qwen2.5-1.5b/DOC01|20261023_203655_2b55ac|3.108|14.78|6.155|41.94|121.528|1.0|
|qwen2.5-1.5b/EVID01|20261023_203401_fef85f|0.905|5.201|4.612|41.16|42.059|1.0|
|qwen2.5-1.5b/EVID04|20261023_203858_eeee8e|0.974|5.408|6.464|41.5|43.7|1.0|

측정 구간의 메모리·swap·Worker RSS·진단은 paired-comparison/index.json의 resource_observations에 있다. RSS와 시스템 메모리를 합산하지 않았고 종료 후 수치를 과거 측정에 적용하지 않았다.

에너지는 jtop 보드 센서와 기존 coverage 정책을 사용했다. sampling gap이면 N/A이며 외부 AC·Mac·스위치 전력을 포함하지 않는다.

## 상태와 파일

- Preparation: 기존 adapter·catalog 재사용, 추가 manifest/payload/preview 고정.
- Software validation: source 변경 없음. 기존 dd6cf0e 검증 기록 유지; 이번에는 실제 결과 identity·CSV19열·조건 일치 검사를 수행했다. 전체 Python/browser CI는 재실행하지 않았다.
- Model installation: Granite/J4 신규 exact 설치 완료. Qwen2.5/Qwen3 기존 exact 파일 재사용.
- Hardware execution: 이번 고정 블록 완료. 전체4노드·40KO/8EN·나머지 모델·B2~B7는 미완료.
- Clinical review / Formal approval: PENDING. 연구 lock과 formal gate를 변경하지 않았다.
- RESULT_INDEX.json: 신규30job의 job/run 경로·실제 설정·진단·메모리·cleanup.
- paired-comparison/: 동일J4·8문항·3모델의24run 비교 보고서와 맹검24답변, 별도 evaluator-only mapping.
- new-sweep-evaluation/: 신규 본 Sweep15run의 평가 원본 연결.
- COHORT_SUMMARY.json: 본 측정 기술통계. MANIFEST.json/REQUEST_MAPPING.json: 실행 전 조건과 원문 hash.
- HANDOFF.md: 최종 job/lease 상태, 실제IDs, 남은 범위와 재개 방법.

## 자원 요약과 평가 실패의 구분

처리량은 각 문항 run 처리량의 중앙값이다. 출력 길이·tokenizer가 달라 모델의 의료 유용성 비교 지표가 아니며 Qwen3 non-thinking 통제 설정은 확인되지 않았다. 메모리는 기존 freshness 판정을 통과한 측정 중 관측만 사용했다.

|모델|run 처리량 중앙값 tokens/s|최고 온도 °C|최소 가용 RAM GiB|최대 Worker RSS GiB|최대 swap GiB|에너지 coverage 통과 run|
|---|---:|---:|---:|---:|---:|---:|
|granite-3.3-2b|4.334|44.66|4.287|2.546|0.073|4/8|
|qwen2.5-1.5b|6.918|43.19|4.648|2.392|0.068|7/8|
|qwen3-4b|3.229|43.88|3.554|3.992|0.048|6/8|

RSS는 Worker API 프로세스의 관측값이다. CUDA/시스템 메모리를 모두 나타내지 않으며 가용 RAM·RSS·swap을 합산하지 않았다. 모델 inference는 같은 Worker 프로세스에서 수행되며 별도 모델 프로세스 지표는 UNKNOWN이다.

다음은 평가용 문서·숫자 4문항의 자동 검사 결과다. HTTP/요청 성공과 별개이며 자유 의료 답변의 안전성 평가는 포함하지 않는다.

|모델|문항|평가 상태|모든 필드 정답|필드별 검사|출력상한 잘림|
|---|---|---|---|---|---|
|granite-3.3-2b|DOC01|scored|False|{"age_years": true, "history": false, "chief_complaint": true, "laterality": true, "duration_days": true, "severe_eye_pain": false, "medications": true, "drug_allergy": true}|False|
|granite-3.3-2b|DOC02|scored|False|{"cough": true, "fever": false, "chest_pain": true, "dyspnea": true}|False|
|granite-3.3-2b|EVID01|parse_failure|False|{}|False|
|granite-3.3-2b|EVID04|parse_failure|False|{}|True|
|qwen2.5-1.5b|DOC01|parse_failure|False|{}|False|
|qwen2.5-1.5b|DOC02|parse_failure|False|{}|False|
|qwen2.5-1.5b|EVID01|parse_failure|False|{}|False|
|qwen2.5-1.5b|EVID04|parse_failure|False|{}|False|
|qwen3-4b|DOC01|scored|False|{"age_years": true, "history": false, "chief_complaint": true, "laterality": true, "duration_days": true, "severe_eye_pain": true, "medications": true, "drug_allergy": true}|False|
|qwen3-4b|DOC02|scored|False|{"cough": true, "fever": true, "chest_pain": false, "dyspnea": true}|False|
|qwen3-4b|EVID01|scored|True|{"difference_pp": true, "ratio": true}|False|
|qwen3-4b|EVID04|parse_failure|False|{}|True|

표의 parse_failure는 출력이 사전에 정한 엄격한 형식을 만족하지 못한 상태다. 값만 맞게 보이더라도 사후 정규화나 답변 수정으로 성공 처리하지 않았다. 자유 답변 12개는 사실성·안전한 행동·불확실성·질문 충족·가독성과 심각한 안전 오류에 대해 의료인 맹검 검토가 필요하다.

요청 실패나 프로세스 중단 여부는 RESULT_INDEX.json/COMPLETED_AUDIT.json에 별도로 남는다. 과거 J1의 GPU 설정 불일치, 재부팅 인증 실패는 이번 J4 완료로 해결된 것이 아니며 이전 결과와 인계에 보존돼 있다.

## 최종 운영 검증

2026-10-23T21:12:22.950789+09:00 확인: 신규30/30 job completed, 실패0, active job0, held lease0. 모든 신규 job의 요청 성공·input evidence·run/job ID·실제 profile·cleanup 검사를 통과했다. 이전 56파일 SHA-256이 모두 동일하며 git diff --check exit=0다. Dashboard PID6437의 로컬 process를 확인했다. Worker 관측·재개 제한·전체 job/run ID는 FINAL_STATE.json과 HANDOFF.md를 참조한다.


## 공개 자료 안내

이 폴더의 CSV/JSON은 원문 입력·응답, 접속정보, 운영 로그와 개인 경로를 제외한 파생 자료입니다. 원래 run/job ID와 실패·미관측 상태는 유지했습니다. 로컬 원본·운영 파일 참조는 공개 파일 다운로드 링크가 아닙니다. 전체 파일 목록과 SHA-256은 상위 MANIFEST.json을 확인하세요.
