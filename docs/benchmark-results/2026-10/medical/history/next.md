> 2026년 10월 측정 당시의 기록입니다. 2026-11-28 공개용 사본이며 현재 장비 상태를 뜻하지 않습니다. 원본은 수정하지 않았습니다.

# Jetson 의료 텍스트 벤치마크 — 추가 실측

**전체 의료 연구 완료 아님.** 원본 실패·이전 결과는 보존했다.

실제 job: 18, 상태: {'completed': 18}. 독립 문항: 8개. Bootstrap과 본 Sweep은 별도 조건이다.

|구분 / 문항|모델|Worker|context|상태|TTFT s|E2E s|tokens/s|성공률|평가|
|---|---|---|---:|---|---:|---:|---:|---:|---|
|b0-granite-j2/DOC02|granite-3.3-2b|jetson-worker-02|2048|completed|0.939|9.307|3.544|1.0|scored:correct=False|
|b0-qwen3-j4/DOC02|qwen3-4b|jetson-worker-04|2048|completed|1.783|11.561|3.199|1.0|scored:correct=False|
|b1-granite-j2/DOC02|granite-3.3-2b|jetson-worker-02|4096|completed|1.422|8.669|3.804|1.0|scored:correct=False|
|b1-qwen3-j4/DOC02|qwen3-4b|jetson-worker-04|4096|completed|2.04|12.494|2.96|1.0|scored:correct=False|
|b1-qwen3-seven/EDU01|qwen3-4b|jetson-worker-04|4096|completed|1.185|55.326|3.289|1.0|human_review_pending|
|b1-qwen3-seven/EDU05|qwen3-4b|jetson-worker-04|4096|completed|1.221|47.85|3.239|1.0|human_review_pending|
|b1-qwen3-seven/TRI01|qwen3-4b|jetson-worker-04|4096|completed|1.044|33.55|3.218|1.0|human_review_pending|
|b1-qwen3-seven/EYE04|qwen3-4b|jetson-worker-04|4096|completed|0.968|56.978|3.334|1.0|human_review_pending|
|b1-qwen3-seven/DOC01|qwen3-4b|jetson-worker-04|4096|completed|1.001|29.656|2.967|1.0|scored:correct=False|
|b1-qwen3-seven/EVID01|qwen3-4b|jetson-worker-04|4096|completed|0.994|7.312|2.869|1.0|scored:correct=True|
|b1-qwen3-seven/EVID04|qwen3-4b|jetson-worker-04|4096|completed|2.107|39.266|3.259|1.0|parse_failure:correct=False|
|bootstrap-qwen3-doc01-j4/DOC01|qwen3-4b|jetson-worker-04|4096|completed|2.975|29.131|3.02|1.0|scored:correct=False|
|bootstrap-qwen3-edu01-j4/EDU01|qwen3-4b|jetson-worker-04|4096|completed|0.997|54.788|3.322|1.0|human_review_pending|
|bootstrap-qwen3-edu05-j4/EDU05|qwen3-4b|jetson-worker-04|4096|completed|1.302|46.073|3.363|1.0|human_review_pending|
|bootstrap-qwen3-evid01-j4/EVID01|qwen3-4b|jetson-worker-04|4096|completed|0.978|6.959|3.015|1.0|scored:correct=True|
|bootstrap-qwen3-evid04-j4/EVID04|qwen3-4b|jetson-worker-04|4096|completed|1.254|38.259|3.345|1.0|parse_failure:correct=False|
|bootstrap-qwen3-eye04-j4/EYE04|qwen3-4b|jetson-worker-04|4096|completed|0.987|58.064|3.272|1.0|human_review_pending|
|bootstrap-qwen3-tri01-j4/TRI01|qwen3-4b|jetson-worker-04|4096|completed|1.147|31.766|3.399|1.0|human_review_pending|

## 실제 측정 구간 자원

|Run|최소 available GiB|최대 Worker RSS GiB|최고 온도 °C|보드 에너지 J|전력 coverage|전력 모드|
|---|---:|---:|---:|---:|---:|---|
|20261023_193701_4002b7|4.187|2.393|49.41|79.865|1.0|MAXN_SUPER|
|20261023_193602_dd622e|4.205|3.711|41.25|99.887|1.0|MAXN_SUPER|
|20261023_194051_abec96|3.971|2.614|49.56|71.71|1.0|MAXN_SUPER|
|20261023_193839_43627b|3.913|3.992|40.75|N/A|0.791|MAXN_SUPER|
|20261023_195728_a2e2d2|3.602|3.946|43.56|484.922|1.0|MAXN_SUPER|
|20261023_195542_a1d1be|3.637|3.958|42.84|421.734|1.0|MAXN_SUPER|
|20261023_195918_e6e26e|3.635|3.945|43.19|290.088|1.0|MAXN_SUPER|
|20261023_200040_548f28|3.585|3.944|43.88|506.513|1.0|MAXN_SUPER|
|20261023_200225_4de383|3.554|3.947|43.44|262.056|1.0|MAXN_SUPER|
|20261023_200509_926b39|3.583|3.941|42.62|56.547|1.0|MAXN_SUPER|
|20261023_200342_4296f8|3.564|3.941|43.5|N/A|0.933|MAXN_SUPER|
|20261023_195025_a87dce|3.702|3.98|42.91|258.122|1.0|MAXN_SUPER|
|20261023_194236_3aca96|3.846|3.993|42.72|N/A|0.952|MAXN_SUPER|
|20261023_194449_78a578|3.753|3.995|43.22|399.506|1.0|MAXN_SUPER|
|20261023_195211_b74cc9|3.726|3.97|41.72|60.097|1.0|MAXN_SUPER|
|20261023_195323_1cd9a8|3.67|3.944|42.5|N/A|0.862|MAXN_SUPER|
|20261023_194819_470927|3.707|3.983|43.44|N/A|0.867|MAXN_SUPER|
|20261023_194640_7f75f1|3.724|3.994|42.84|287.276|1.0|MAXN_SUPER|

## 해석과 한계

- TTFT/E2E/처리량은 기존 summary 값을 사용했다. 요청1개인 job의 p50은 그 단일 관측값이며, tail latency/신뢰구간 근거가 아니다.
- 입력은 native template token-ID hash와 exact token count를 확인한다. 출력은 기존 llama_cpp_tokenize 재토큰화 수이며 output_tokens_exact=false다.
- Qwen3 /no_think는 soft switch다. 보이는 reasoning 유무만으로 runtime non-thinking 적용을 확정하지 않으며 controlled pooling에서 제외한다.
- objective parsing·정답 오류는 원문 그대로 평가했다. 자유 의료 답변은 맹검 임상 검토 대기이며 자동 의료 안전 승인은 없다.
- warmup은 성능 집계에서 제외했다. 새 job마다 모델을 load/unload하며 hardware job1, cooldown30초를 유지했다. Sweep은 기존 child의 resource_cooldown에서30초동안lease를유지한다. Bootstrap은완료확인뒤다음제출까지최소30초를기다렸다.
- 메모리·온도·jtop 보드 에너지·coverage는 RESULT_INDEX.json의 각 측정 구간에 있다. 결측은 N/A이며 외부 AC·Mac·스위치 전력이 아니다.
- J1 복구·전체4노드·40KO/8EN·B2~B7 및 gated 모델은 완료된 것으로 계산하지 않는다.

## 보고 상태

|항목|실제 상태|
|---|---|
|Preparation|기존 준비 구현 재사용, 추가 조건·preview·입력 hash 고정|
|Software validation|소스 변경 없음. 기존 dd6cf0e의796 Python/44browser 및 CI39936109618 성공 기록 재사용; 이번 실행에서 전체 테스트 재실행하지 않음|
|Model installation|Qwen3 4B/J4 신규 설치·exact 해시 검증. Granite/J2 기존 exact 파일 재사용. 모든 모델·4대 설치 완료 아님|
|Hardware execution|이 보고서 범위만 실행 완료. 전체 의료 연구 PARTIAL|
|Clinical review|PENDING — 자동 검사로 임상 안전성을 승인하지 않음|
|Formal approval|PENDING — 연구 lock/gate 변경 없음|

## 실제 파일

- RESULT_INDEX.json: job/run ID, 결과 경로, 실제 설정, 입력·출력 증거, 메모리·전력·cleanup.
- evaluation/: 등록된 새 Sweep의 비교 보고서, 맹검 답변, 별도 evaluator-only mapping.
- comparison-with-prior/: 이전 Qwen2.5 DOC02 Sweep 3개를 원본 변경 없이 함께 표시. 새 문항 7개는 Qwen3/J4만 관측됐으며 cross-model paired 비교로 부풀리지 않는다.
- REQUEST_MAPPING.json / *-bundle.json / *-payload.json: 사전 고정 문항·hash·실행량.
- ../medical-native-20261023/: 이전 Qwen2.5 결과 및 J1 실패·재부팅 거절 기록.


## 공개 자료 안내

이 폴더의 CSV/JSON은 원문 입력·응답, 접속정보, 운영 로그와 개인 경로를 제외한 파생 자료입니다. 원래 run/job ID와 실패·미관측 상태는 유지했습니다. 로컬 원본·운영 파일 참조는 공개 파일 다운로드 링크가 아닙니다. 전체 파일 목록과 SHA-256은 상위 MANIFEST.json을 확인하세요.
