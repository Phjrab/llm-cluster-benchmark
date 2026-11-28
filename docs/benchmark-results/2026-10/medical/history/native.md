> 2026년 10월 측정 당시의 기록입니다. 2026-11-28 공개용 사본이며 현재 장비 상태를 뜻하지 않습니다. 원본은 수정하지 않았습니다.

# Jetson 의료 텍스트 실측 — native input 후속 결과

2026-10-23. **전체 의료 벤치마크 완료 아님.** Qwen2.5 1.5B Instruct Q4_K_M / DOC02 단일 합성 문항의 B0와 제한된 B1 결과다.

## 실제 완료 범위

- 이번 job 7개: failed 1, completed 6.
- B1 Sweep `medical-b1-qwen-doc02-j234-20261023`: completed, coverage `{'blocked': 0, 'cancelled': 0, 'completed': 3, 'failed': 0, 'needs_reconciliation': 0, 'pending': 0, 'running': 0, 'skipped': 0, 'total': 3, 'terminal': 3}`. 기존 서버 루프로 순차 실행, cooldown 30초.
- Jetson 1 실패는 보존했다. 요청 GPU layer 18 → factory 10으로 변경돼 추론 전에 중단됐다. cleanup 검증 및 lease 해제 완료.
- Jetson 1 정상 재부팅 요청은 sudo 인증 필요로 거절됐다. 실제 재부팅은 없으며 Worker API를 다시 시작했다. postreboot payload는 미실행.
- 원래 GPU30 실패와 이전 GPU18 추정 토큰 실행은 `../medical-operations-20261023`에 보존돼 있다. 새 성공으로 덮어쓰지 않았다.

## 실행 조건과 성능

공통: threads6 / batch256 / GPU argument18 / C1 / request1 / warmup1 / output cap128 / temperature0 / top_p0.9 / seed42 / timeout600s. B0 ctx2048, B1 ctx4096. 실제 GPU layer 배치는 runtime에서 노출하지 않아 UNKNOWN이며 factory 인자만 검증됐다. Mac은 Controller다.

|Block|Worker|Status|Input tokens|TTFT s|E2E s|tokens/s|request success|peak °C|
|---|---|---|---:|---:|---:|---:|---:|---:|
|B0|jetson-worker-01|failed|N/A|N/A|N/A|N/A|N/A|N/A|
|B0|jetson-worker-02|completed|224|5.797|20.544|1.801|1.0|50.41|
|B0|jetson-worker-03|completed|224|1.208|6.085|6.075|1.0|47.91|
|B0|jetson-worker-04|completed|224|1.786|5.401|6.844|1.0|39.88|
|B1-subset|jetson-worker-02|completed|224|0.892|5.875|6.293|1.0|49.03|
|B1-subset|jetson-worker-03|completed|224|1.162|6.017|6.145|1.0|47.41|
|B1-subset|jetson-worker-04|completed|224|1.027|5.368|6.888|1.0|39.94|

성공 측정의 입력은 native chat template로 준비한 exact token-ID SHA-256과 원문/template/model 해시를 함께 저장했다. 측정 전 검사와 실제 응답의 token evidence가 연결됐다. CSV 19-column 유지.

출력 6개는 모두 `finish_reason=stop`이며 length 종료는 아니었다. 출력 수 37은 `llama_cpp_tokenize`로 생성 문자열을 재토큰화한 값이다. `output_tokens_exact=false`로 저장했으며, 표의 처리량과 토큰당 에너지도 이 재토큰화 수 기준이다. native 생성 token-ID 수와 EOS/stop-sequence의 세부 종료 원인은 미관측이다. 입력 224토큰의 exact 검증과 구분한다.

## 메모리·전력 관측

|Block / Worker|Available RAM min MiB|Worker RSS max MiB|Swap max MiB|Energy J (jtop)|Coverage|
|---|---:|---:|---:|---:|---:|
|B0 / jetson-worker-01|N/A|N/A|N/A|N/A|N/A|
|B0 / jetson-worker-02|4365.75|2370.152|900.0|N/A|0.126|
|B0 / jetson-worker-03|4510.87|2386.137|0.0|44.47|1.0|
|B0 / jetson-worker-04|5282.82|2385.574|0.0|41.9|1.0|
|B1-subset / jetson-worker-02|4297.12|2433.777|900.0|46.517|1.0|
|B1-subset / jetson-worker-03|4397.84|2452.328|0.0|43.802|1.0|
|B1-subset / jetson-worker-04|5174.27|2449.004|0.0|41.378|1.0|

J3는 15W, J1/J2/J4는 MAXN_SUPER이며 jetson_clocks OFF다. 전력 모드를 변경하지 않았다. RSS와 시스템 메모리를 더하지 않았다. 값은 각 실행 구간 표본이며 종료 후 관측값을 과거 구간에 적용하지 않았다.
전력/에너지는 기존 jtop board sensor와 bounded-power-gap-v1의 관측값이다. 외부 AC 전력계 측정이 아니며 Mac·어댑터·네트워크 전체 에너지를 포함하지 않는다. coverage가 불완전한 실행의 에너지/효율은 N/A이고 표본 간 보간으로 채우지 않았다.

## 평가와 실패 해석

- evaluator는 원문 응답을 그대로 채점했다. Markdown code fence를 지우거나 정답 힌트를 추가하지 않았다.
- 평가 상태: Counter({'parse_failure': 6}). 각 노드·context 반복은 새로운 독립 의료 문항이 아니다.
- 통신/생성 성공과 strict JSON 평가 성공은 별개다. 형식 오류를 정상 품질 표본으로 바꾸지 않았다.
- J1: 요청/적용 GPU 인자 불일치는 CONFIRMED. Worker 로그의 LlamaModel sampler AttributeError는 관측됐다. 로드 실패의 근본 원인·OOM은 INSUFFICIENT_EVIDENCE. 현재 available memory만으로 원인을 확정하지 않는다.
- 각 노드/context n=1이고 서로 전력 모드/메모리 상태가 다르다. 신뢰구간, 모델 품질 순위, 한국어 의료 안전성, power-mode 인과효과는 주장하지 않는다. 1/2/3/4노드 요청분산 scaling 및 RPC는 이번 실측에 포함되지 않았다.
- 전체 40KO/8EN, 나머지 모델, B2~B7은 미실행이다. 원래 B1 640job 설계도 미제출이며 이번 별도 3job을 그 계획의 완료량으로 바꾸지 않는다.

## Software / delivery / operation

- commit `dd6cf0ef3f0311450a42df5816509330e0cb7c7b`를 의료 feature에 non-force push. main 변경/PR merge 없음.
- local Python796, browser44 통과. exact hosted CI39936109618: Linux/macOS/browser SUCCESS.
- Controller + Jetson4대 source tree 실제 배포 검증. 기존 결과·inventory 등 Controller 파일 6,872개 보존 검사 및 Worker 모델 별도 보존 검사. J3/J4만 catalog Qwen 설치, exact SHA 검증. J1/J2 파일 재사용.
- source tree SHA `efc2365e5079fd1240582f3075eff6c2a551c9ddce5d3450ccef3a2121002bb7`; llama-cpp-python0.3.20 CUDA runtime fingerprint `05e2c27b3bf0eff2` (40자리 upstream commit 아님).
- Model installation: Qwen4대 완료. Hardware: 제한된 실측 완료/실패는 위 표. Clinical review PENDING. Formal approval PENDING. 연구 lock/gate 불변.

## 파일과 인수

- `RESULT_INDEX.json`: 실패 포함 모든 새 job/run, 적용 설정, memory/telemetry, 평가와 실제 경로.
- `b1-evaluation/`: 기존 evaluator의 결과 index, 비교 보고서, 맹검 review export, evaluator-only 매핑.
- `B0_MANIFEST.json`, `B0_RECOVERY_AMENDMENT.json`, `b1-j234-bundle.json`: 실행량/별도 조건/제외 이유.
- `deployment/`, `ci.json`, `j1-reboot.json`, `j1-load-failure-evidence.json`: 배포·CI·복구/진단 근거.
- `HANDOFF.md`: 최종 상태·남은 작업·재개 방법. 실제 연구 결과와 운영 로그는 Git에 올리지 않았다.


## 공개 자료 안내

이 폴더의 CSV/JSON은 원문 입력·응답, 접속정보, 운영 로그와 개인 경로를 제외한 파생 자료입니다. 원래 run/job ID와 실패·미관측 상태는 유지했습니다. 로컬 원본·운영 파일 참조는 공개 파일 다운로드 링크가 아닙니다. 전체 파일 목록과 SHA-256은 상위 MANIFEST.json을 확인하세요.
