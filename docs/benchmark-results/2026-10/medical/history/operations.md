> 2026-10-23 당시의 기능 검사 기록. 최신 40문항 cohort와 pooling하지 않습니다.

# 초기 B0 — GPU 설정 불일치와 exact-input 미확보



Mac은 Controller 전용. Jetson 4대는 기존 inventory 그대로이며 약 7.6 GiB RAM의 Orin Nano 계열이다.
전력 모드의 실제 관측은 J1/J2/J4 `MAXN_SUPER`, J3 `15W`; clock은 telemetry `OFF`다. 이 설정을 변경하지 않았다.
따라서 현재 네 대를 동일 전력 모드의 homogeneous scaling 조건으로 간주할 수 없다.

모델: `qwen2.5-1.5b/qwen2.5-1.5b-instruct-q4_k_m.gguf`.
SHA-256 `6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e`, size 1,117,320,736 bytes.
GGUF revision `91cad51170dc346986eccefdc2dd33a9da36ead9`.
J1/J2에서 측정 전 파일 검증했다. J3/J4는 모델 목록이 비어 있다.

두 조건 공통: DOC02 합성 기록, C1, context2048, threads6, batch256, max output128,
temperature0, top_p0.9, seed42, timeout600s, warmup1, measured request1,
full response 저장, lifecycle diagnostics, require_uniform_config=true.
첫 조건 GPU layers30, 다음 별도 조건18. 실제 physical GPU layer 배치는 backend API에서 미노출(null).
두 번째 조건은 requested/factory18 일치; backend reported ctx/threads/batch 일치.
llama-cpp-python0.3.20/CUDA, runtime fingerprint `05e2c27b3bf0eff2`를 그대로 기록한다.
16자리 fingerprint를 40자리 source commit으로 바꾸지 않았다. KV cache type은 runtime default/UNKNOWN.

## 실제 실행

|조건|Job|Run|결과|
|---|---|---|---|
|GPU30 원본|`job_20261023_182425_980ce4`|`20261023_182426_1f4743`|로드가 GPU18로 조정돼 uniform 검사에서 실패. 측정 요청 0|
|GPU18 별도 기능 검사|`job_20261023_182641_0b2bbb`|`20261023_182643_94fc68`|측정 요청 1/1 처리 성공; cleanup 확인|

첫 실패의 native fallback 원인은 INSUFFICIENT_EVIDENCE다. 제한된 Worker log/커널 조사에서
OOM/저전압 근거를 발견하지 못했지만 이를 해당 문제가 없었다는 증명으로 해석하지 않는다.
원래 실패를 성공으로 교체하지 않았고 timeout/concurrency를 완화하지 않았다.

### GPU18 조건에서 관측한 값 (단일 기능 검사, 성능 순위 아님)

- TTFT: **5.170 s**
- E2E: **34.356 s**
- 기존 summary 기준 cluster throughput: **1.077 tokens/s**
- 처리 성공률: **1/1 (100%)**, generated tokens37, finish_reason=stop. 출력 상한128과 실제 출력37을 구분한다.
- input tokens200은 `llama_cpp_tokenize`, **exact=false**. rendered_prompt_sha256=null.
- 온도 평균 49.18°C / 관측 peak 49.53°C.
- 시스템 available 최소 3914.11 MiB / used 최대 3694.24 MiB.
- Worker RSS 관측 최대 2337.25 MiB; swap 최대 521.50 MiB.
  RSS와 시스템 메모리를 더하지 않았다. 값은 이 실행의 실제 sample 구간만 사용했다.
- jtop 전력 sample은 있으나 coverage 4.42%, 최대 gap4.138s로 정책 탈락.
  **energy/tokens per joule/requests per joule는 N/A**. 설정상 전력 모드나 정격으로 소비전력을 만들지 않았다.

정답은 입력으로 전달하지 않고 종료 후 evaluator-only rubric으로 평가했다.
응답에 Markdown code fence가 포함돼 strict JSON parsing이 실패했다. 원본을 수정·벗겨서 통과시키지 않았다.
의료 정확도 순위·안전성·한국어 우수성 주장은 없다. 같은 문항 1개이며 tail latency/CI를 추정하지 않는다.
