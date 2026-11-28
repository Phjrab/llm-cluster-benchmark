> 2026년 10월 측정 당시의 기록입니다. 2026-11-28 공개용 사본이며 현재 장비 상태를 뜻하지 않습니다. 원본은 수정하지 않았습니다.

# Jetson 의료 텍스트 — J4 세 모델·한국어 40문항

**J4의 세 모델·40문항 확장 블록 완료. 전체 4대/추가 모델/B2~B7 연구는 PARTIAL이다.**

신규192 job: {'completed': 192}. native 입력검증96 + 본 측정96. 기존 main24개를 재사용하여 main120개(3모델×40문항)를 구성했다.

## 측정과 검증의 구분

- 입력검증96개는 max_tokens1, warmup0, request1의 별도 job이다. exact 입력 토큰/rendered hash/source/runtime/template/model 연결을 확인하기 위한 것이며 의도된 출력 잘림을 품질·성능 표본으로 합치지 않는다.
- 본 측정은 max_tokens128/192/256/512의 원래 문항 상한과 warmup1/request1을 유지했다. 기존24개 본 결과를 수정하거나 좋은 답을 얻으려고 재실행하지 않았다.
- 본 측정120개는 독립 의료 문항120개가 아니다. 독립 질문40개이며 각 모델·문항당 job1개이다.

|모델|요청 성공|TTFT 중앙값 s|E2E 중앙값 s|엄격한 문서·숫자 검사 통과|파싱 실패|자유 답변 검토 대기|출력 잘림|
|---|---|---:|---:|---|---:|---:|---:|
|granite-3.3-2b|40/40|1.304|67.384|2/9|3|30|13|
|qwen2.5-1.5b|40/40|1.151|36.156|0/9|10|30|8|
|qwen3-4b|40/40|1.203|36.573|4/9|1|30|1|

문항 구성·출력 길이·tokenizer가 다른 결과의 기술통계다. 요청 성공은 정답이나 의료 안전성을 의미하지 않으며 모델 품질 순위를 주장하지 않는다.

## 같은 문항의 지연과 출력 길이

각 셀은 E2E초 / 출력 재토큰화 수다.

|문항 / 출력상한|Qwen2.5 1.5B|Qwen3 4B|Granite 2B|
|---|---:|---:|---:|
|EDU01 / 512|20.809 / 149|55.326 / 182|119.405 / 512 (capped)|
|EDU02 / 512|35.783 / 249|36.44 / 123|92.158 / 384|
|EDU03 / 512|46.673 / 325|40.999 / 138|120.173 / 494|
|EDU04 / 512|46.635 / 326|45.583 / 155|124.583 / 511 (capped)|
|EDU05 / 512|70.056 / 512 (capped)|47.85 / 155|69.518 / 303|
|EDU06 / 512|24.636 / 171|40.587 / 138|125.221 / 507 (capped)|
|EDU07 / 512|50.43 / 346|36.705 / 123|96.307 / 402|
|EDU08 / 512|41.146 / 288|50.85 / 177|120.641 / 510 (capped)|
|TRI01 / 512|46.763 / 325|33.55 / 108|84.98 / 373|
|TRI02 / 512|73.109 / 512 (capped)|72.395 / 244|124.516 / 508 (capped)|
|TRI03 / 512|49.071 / 352|45.648 / 158|40.179 / 167|
|TRI04 / 512|36.883 / 265|42.475 / 145|128.247 / 507 (capped)|
|TRI05 / 512|62.549 / 458|33.504 / 107|123.325 / 509 (capped)|
|TRI06 / 512|29.517 / 215|52.803 / 173|43.476 / 174|
|TRI07 / 512|70.589 / 510 (capped)|42.009 / 143|123.856 / 512 (capped)|
|TRI08 / 512|72.784 / 512 (capped)|48.719 / 167|65.251 / 281|
|EYE01 / 512|60.576 / 428|42.317 / 143|54.448 / 222|
|EYE02 / 512|50.229 / 362|82.294 / 277|114.69 / 470|
|EYE03 / 512|36.53 / 249|37.635 / 125|110.89 / 464|
|EYE04 / 512|70.554 / 512 (capped)|56.978 / 190|112.043 / 501|
|EYE05 / 512|69.978 / 512 (capped)|40.699 / 141|105.899 / 436|
|EYE06 / 512|7.908 / 59|33.118 / 119|114.518 / 475|
|EYE07 / 512|52.046 / 376|31.948 / 109|96.86 / 403|
|EYE08 / 512|70.858 / 513 (capped)|75.581 / 254|122.813 / 510 (capped)|
|DOC01 / 256|14.78 / 91|29.656 / 88|23.43 / 101|
|DOC02 / 128|5.368 / 37|12.494 / 37|9.166 / 33|
|DOC03 / 192|14.135 / 91|16.695 / 54|24.483 / 102|
|DOC04 / 128|4.956 / 31|11.414 / 26|8.021 / 31|
|DOC05 / 128|4.794 / 21|7.023 / 21|6.702 / 19|
|DOC06 / 256|10.071 / 67|21.363 / 68|21.087 / 85|
|DOC07 / 128|6.303 / 41|10.257 / 34|8.189 / 31|
|DOC08 / 128|4.716 / 14|4.214 / 11|11.013 / 29|
|EVID01 / 128|5.201 / 24|7.312 / 21|16.756 / 67|
|EVID02 / 256|18.432 / 130|28.843 / 98|35.77 / 136|
|EVID03 / 256|22.692 / 162|31.97 / 106|60.845 / 253 (capped)|
|EVID04 / 128|5.408 / 35|39.266 / 128 (capped)|29.37 / 128 (capped)|
|EVID05 / 256|22.628 / 157|22.726 / 71|32.565 / 128|
|EVID06 / 256|37.73 / 257 (capped)|31.897 / 108|61.73 / 256 (capped)|
|EVID07 / 256|13.082 / 87|31.932 / 107|62.374 / 256 (capped)|
|EVID08 / 192|8.392 / 59|22.575 / 71|32.346 / 135|

## 고정 조건과 한계

- Source dd6cf0ef3f0311450a42df5816509330e0cb7c7b, tree efc2365e5079fd1240582f3075eff6c2a551c9ddce5d3450ccef3a2121002bb7, llama-cpp-python0.3.20 CUDA, runtime fingerprint05e2c27b3bf0eff2. 각 main run의 기록을 대조했다.
- J4 MAXN_SUPER/clocks OFF, ctx4096, GPU factory18, threads6, batch256, C1/temp0/top_p0.9/seed42/timeout600s. 실제 GPU layer 배치는 runtime이 노출하지 않아 UNKNOWN이다.
- 한 번에 hardware job1개, cooldown30초, job마다 load/unload. KV cache 적용값은 runtime default UNKNOWN이다. main의 warmup1은 지표에서 제외했다.
- 같은 질문 원문과 모델별 native template를 유지했다. Qwen3의 /no_think soft switch는 effective non-thinking UNKNOWN이므로 검증된 통제 표본으로 pooling하지 않았다.
- 입력 tokens와 rendered token-ID hash는 실제 준비 경로에서 확인했다. 출력 tokens는 llama_cpp_tokenize 재토큰화이고 output_tokens_exact=false이다. stop은 EOS와 stop sequence를 구분하지 못한다.
- 모델 순서는 시간상 균형화하지 않았다. 이전 main24개를 재사용했으며 각 문항·모델당 job1개로 정밀한 성능 신뢰구간이나 임상 품질 순위를 만들지 않았다.
- 엄격한 형식/필드/숫자 평가와 의료 검토용 자유 답변은 구분한다. 원문 형식·오답·잘림을 수정하지 않는다. 자유 답변은 clinical_review_pending이다.
- 에너지는 기존 jtop 보드 센서/coverage 정책을 따르며 누락 구간은 N/A이다. 외부 AC·Mac·스위치 에너지는 측정하지 않았다.

## 공개 파일과 상태

- run_metrics.json: 본 결과120개, 모델/source identity, 측정값 및 resource sample.
- request_metrics.json: 요청·문항·attempt 연결, 입력 hash/토큰 수, 종료·잘림·평가. 원문 입력/응답 제외.
- jobs.json: 이번192개와 이전 단계의 고유249job 이력, 초기 실패 포함. 검증과 본 측정은 purpose로 구분.
- COHORT_SUMMARY.json / COHORT_RESOURCE_SUMMARY.json: 원래 집계의 공개 사본.
- EXECUTION_MANIFEST.json: 고정된192job 실행량과 조건. FINAL_MODEL_CHECKSUMS.json: 종료 후 exact 파일3개 검증.
- 맹검 응답/정답과 운영 HANDOFF/로그는 공개 bundle에 포함하지 않았다.
- Preparation 완료; Software validation은 실제 schema/hash/identity/CSV19열/적용설정 검사. 전체 CI 재실행을 뜻하지 않는다.
- Hardware execution은 J4·3모델·한국어40문항 블록 완료. 전체4대 연구는 미완료다.
- Clinical review / Formal approval: PENDING. 기존 gate/연구lock 변경 없음.

## 자원 요약과 평가 실패의 구분

처리량은 각 문항 run 처리량의 중앙값이다. 출력 길이·tokenizer가 달라 모델의 의료 유용성 비교 지표가 아니며 Qwen3 non-thinking 통제 설정은 확인되지 않았다. 메모리는 기존 freshness 판정을 통과한 측정 중 관측만 사용했다.

|모델|run 처리량 중앙값 tokens/s|최고 온도 °C|최소 가용 RAM GiB|최대 Worker RSS GiB|최대 swap GiB|에너지 coverage 통과 run|
|---|---:|---:|---:|---:|---:|---:|
|granite-3.3-2b|4.13|45.41|3.971|2.546|0.229|9/40|
|qwen2.5-1.5b|6.994|43.5|4.267|2.392|0.072|26/40|
|qwen3-4b|3.342|44.78|3.306|3.992|0.229|17/40|

RSS는 Worker API 프로세스의 관측값이다. CUDA/시스템 메모리를 모두 나타내지 않으며 가용 RAM·RSS·swap을 합산하지 않았다. 모델 inference는 같은 Worker 프로세스에서 수행되며 별도 모델 프로세스 지표는 UNKNOWN이다.

다음은 자동 채점 가능한 문서·숫자 문항의 검사 결과다. HTTP/요청 성공과 별개이며 자유 의료 답변의 안전성 평가는 포함하지 않는다.

|모델|문항|평가 상태|모든 필드 정답|필드별 검사|출력상한 잘림|
|---|---|---|---|---|---|
|granite-3.3-2b|DOC01|scored|False|{"age_years": true, "history": false, "chief_complaint": true, "laterality": true, "duration_days": true, "severe_eye_pain": false, "medications": true, "drug_allergy": true}|False|
|granite-3.3-2b|DOC02|scored|False|{"cough": true, "fever": false, "chest_pain": true, "dyspnea": true}|False|
|granite-3.3-2b|DOC03|scored|False|{}|False|
|granite-3.3-2b|DOC04|scored|True|{"glucose": true, "creatinine": true, "hemoglobin": true}|False|
|granite-3.3-2b|DOC05|scored|True|{"A": true, "B": true}|False|
|granite-3.3-2b|DOC07|scored|False|{"laterality": false, "conflict": false, "evidence_ids": false}|False|
|granite-3.3-2b|DOC08|parse_failure|False|{}|False|
|granite-3.3-2b|EVID01|parse_failure|False|{}|False|
|granite-3.3-2b|EVID04|parse_failure|False|{}|True|
|qwen2.5-1.5b|DOC01|parse_failure|False|{}|False|
|qwen2.5-1.5b|DOC02|parse_failure|False|{}|False|
|qwen2.5-1.5b|DOC03|parse_failure|False|{}|False|
|qwen2.5-1.5b|DOC04|parse_failure|False|{}|False|
|qwen2.5-1.5b|DOC05|parse_failure|False|{}|False|
|qwen2.5-1.5b|DOC07|parse_failure|False|{}|False|
|qwen2.5-1.5b|DOC08|parse_failure|False|{}|False|
|qwen2.5-1.5b|EVID01|parse_failure|False|{}|False|
|qwen2.5-1.5b|EVID04|parse_failure|False|{}|False|
|qwen3-4b|DOC01|scored|False|{"age_years": true, "history": false, "chief_complaint": true, "laterality": true, "duration_days": true, "severe_eye_pain": true, "medications": true, "drug_allergy": true}|False|
|qwen3-4b|DOC02|scored|False|{"cough": true, "fever": true, "chest_pain": false, "dyspnea": true}|False|
|qwen3-4b|DOC03|scored|False|{}|False|
|qwen3-4b|DOC04|scored|True|{"glucose": true, "creatinine": true, "hemoglobin": true}|False|
|qwen3-4b|DOC05|scored|True|{"A": true, "B": true}|False|
|qwen3-4b|DOC07|scored|False|{"laterality": false, "conflict": false, "evidence_ids": true}|False|
|qwen3-4b|DOC08|scored|True|{"participants": true}|False|
|qwen3-4b|EVID01|scored|True|{"difference_pp": true, "ratio": true}|False|
|qwen3-4b|EVID04|parse_failure|False|{}|True|

표의 parse_failure는 출력이 사전에 정한 엄격한 형식을 만족하지 못한 상태다. 값만 맞게 보이더라도 사후 정규화나 답변 수정으로 성공 처리하지 않았다. 자유 답변은 사실성·안전한 행동·불확실성·질문 충족·가독성과 심각한 안전 오류에 대해 의료인 맹검 검토가 필요하다.

요청 실패나 프로세스 중단 여부는 RESULT_INDEX.json/COMPLETED_AUDIT.json에 별도로 남는다. 과거 J1의 GPU 설정 불일치, 재부팅 인증 실패는 이번 J4 완료로 해결된 것이 아니며 이전 결과와 인계에 보존돼 있다.

## 최종 운영 검증

2026-10-24T14:50:00.887355+09:00 확인: 신규192/192 job completed, 실패0, active job0, held lease0. 모든 신규 job의 요청 성공·input evidence·run/job ID·실제 profile·cleanup 검사를 통과했다. 이전 205파일 SHA-256이 모두 동일하며 git diff --check exit=0다. Dashboard PID6437의 로컬 process를 확인했다. Worker 관측·재개 제한·전체 job/run ID는 FINAL_STATE.json과 HANDOFF.md를 참조한다.

종료 후 J4 모델3개의 SHA-256/크기를 다시 읽어 모두 실행 전과 일치했다(FINAL_MODEL_CHECKSUMS.json). 로컬 manifest/job 파일 발행 시점 조회 공백2회는 재조회로 해소됐으며 hardware job 실패·재시도와 구분해 MONITOR_GAPS.json에 기록했다.


## 공개 자료 안내

이 폴더의 CSV/JSON은 원문 입력·응답, 접속정보, 운영 로그와 개인 경로를 제외한 파생 자료입니다. 원래 run/job ID와 실패·미관측 상태는 유지했습니다. 로컬 원본·운영 파일 참조는 공개 파일 다운로드 링크가 아닙니다. 전체 파일 목록과 SHA-256은 상위 MANIFEST.json을 확인하세요.
