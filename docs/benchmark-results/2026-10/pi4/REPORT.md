> 2026년 10월 측정 당시의 기록입니다. 2026-11-28 공개용 사본이며 현재 장비 상태를 뜻하지 않습니다. 원본은 수정하지 않았습니다.

# Raspberry Pi 4대 LLM benchmark — COMPLETED / PASS
갱신: 2026-10-15T19:59:00.657089+09:00

이번 study는 Pi 5 8GB 네 대에서 두 GGUF의 단독·요청 분산을 측정하는 exploratory 비교다. Mac은 Controller만 맡았고 Jetson/RPC는 포함하지 않았다. A는 Debian 13, B/C/D는 Ubuntu 24.04.4로 OS가 달라 이질적인 cluster 결과다. 기존 v5/v6/v7/H01 및 formal lock/gate는 보존했고 정식 1,080회 캠페인은 실행하지 않았다.

## 실제 실행량

| 단계 | 계획 run | 완료 | 실패 | 취소·차단·격리·skip | 실행 중 | 대기 | 상태 |
|---|---:|---:|---:|---:|---:|---:|---|
| smoke 현재 Worker source | 8 | 8 | 0 | 0 | 0 | 0 | completed |
| 이전 source/준비 smoke | 4 | 0 | 3 | 1 cancelled | 0 | 0 | preserved |
| pilot | 18 | 18 | 0 | 0 | 0 | 0 | completed |
| main | 80 | 80 | 0 | 0 | 0 | 0 | completed |

본 계획은 두 모델×8조건×독립5회=80 run/640 measured logical requests. warmup 130회는 별도이며, pilot은18 run/72 measured requests/warmup42회다. 계획량을 실제 완료량으로 표시하지 않는다.

## 실측 성능

단위는 초와 request/s 및 재토큰화 proxy token/s다. 아래 값은 **완료 및 cleanup 해제된 독립 run들의 평균**이다. TTFT/E2E는 각 run의 p50/p95를 각각 평균한 값이며 pooled request percentile과 다르다. 평균별 95% t CI는 cell_summary.csv의 ci95_halfwidth 열에 보존했다. 실패 및 낮은 성공률은 run_metrics/failures의 전체 시도 분모에 보존한다.

| 단계 | 모델 | 조건 | 완료 n | TTFT p50 / p95 평균(s) | E2E p50 / p95 평균(s) | 요청/s 평균 | token/s 평균 | 요청 성공률 |
|---|---|---|---:|---:|---:|---:|---:|---:|
| pilot | Granite 3.3 2B | L-A | 3 | 46.108 / 77.441 | 103.788 / 103.790 | 0.039 | 4.933 | 1.000 |
| pilot | Granite 3.3 2B | RR-AB | 3 | 15.658 / 54.795 | 74.057 / 96.035 | 0.042 | 5.331 | 1.000 |
| pilot | Granite 3.3 2B | RR-ABCD | 3 | 2.030 / 2.086 | 57.433 / 57.890 | 0.069 | 8.833 | 1.000 |
| pilot | Qwen2.5 1.5B | L-A | 3 | 29.220 / 49.402 | 67.363 / 67.363 | 0.059 | 7.598 | 1.000 |
| pilot | Qwen2.5 1.5B | RR-AB | 3 | 9.372 / 35.427 | 49.171 / 65.701 | 0.061 | 7.794 | 1.000 |
| pilot | Qwen2.5 1.5B | RR-ABCD | 3 | 1.324 / 1.332 | 38.042 / 38.180 | 0.105 | 13.405 | 1.000 |
| main | Granite 3.3 2B | L-A | 5 | 45.389 / 81.820 | 104.447 / 105.115 | 0.038 | 4.901 | 1.000 |
| main | Granite 3.3 2B | RR-AB | 5 | 15.246 / 53.212 | 61.146 / 135.579 | 0.047 | 5.967 | 1.000 |
| main | Granite 3.3 2B | RR-ABCD | 5 | 2.062 / 3.140 | 48.433 / 82.957 | 0.076 | 9.686 | 1.000 |
| main | Granite 3.3 2B | RR-CD | 5 | 20.338 / 58.175 | 91.273 / 110.150 | 0.042 | 5.423 | 1.000 |
| main | Granite 3.3 2B | S-A | 5 | 0.338 / 1.397 | 32.372 / 33.446 | 0.031 | 3.951 | 1.000 |
| main | Granite 3.3 2B | S-B | 5 | 0.982 / 2.685 | 55.661 / 57.584 | 0.018 | 2.293 | 1.000 |
| main | Granite 3.3 2B | S-C | 5 | 1.026 / 2.810 | 54.834 / 56.987 | 0.018 | 2.328 | 1.000 |
| main | Granite 3.3 2B | S-D | 5 | 0.746 / 2.333 | 55.433 / 56.972 | 0.018 | 2.299 | 1.000 |
| main | Qwen2.5 1.5B | L-A | 5 | 28.369 / 52.491 | 67.508 / 68.396 | 0.059 | 7.583 | 1.000 |
| main | Qwen2.5 1.5B | RR-AB | 5 | 10.053 / 36.560 | 44.755 / 92.468 | 0.065 | 8.361 | 1.000 |
| main | Qwen2.5 1.5B | RR-ABCD | 5 | 1.674 / 3.936 | 31.956 / 55.689 | 0.115 | 14.660 | 1.000 |
| main | Qwen2.5 1.5B | RR-CD | 5 | 12.370 / 37.912 | 60.321 / 73.786 | 0.064 | 8.160 | 1.000 |
| main | Qwen2.5 1.5B | S-A | 5 | 0.190 / 0.791 | 20.398 / 21.149 | 0.049 | 6.324 | 1.000 |
| main | Qwen2.5 1.5B | S-B | 5 | 0.290 / 1.970 | 35.973 / 37.746 | 0.028 | 3.560 | 1.000 |
| main | Qwen2.5 1.5B | S-C | 5 | 0.289 / 1.511 | 35.129 / 36.411 | 0.028 | 3.645 | 1.000 |
| main | Qwen2.5 1.5B | S-D | 5 | 0.170 / 1.899 | 34.990 / 36.869 | 0.028 | 3.639 | 1.000 |

## 1·2·4대 요청 분산

matched C4 baseline은 L-A다. S-A/B/C/D C1 대비 cluster C4 비율을 순수 노드 scaling으로 주장하지 않는다. RR-CD에는 C/D 단독 C4 baseline이 없어 speedup N/A다. 처리량 비의 unpaired bootstrap 95% CI와 실제 분모 n은 scaling.csv에 보존했다.

| 단계 | 모델 | RR-AB/L-A 요청 처리량 비 | RR-ABCD/L-A 비 | RR-CD speedup |
|---|---|---:|---:|---|
| pilot | Qwen2.5 1.5B | 1.026 | 1.764 | N/A |
| pilot | Granite 3.3 2B | 1.081 | 1.791 | N/A |
| main | Qwen2.5 1.5B | 1.103 | 1.933 | N/A |
| main | Granite 3.3 2B | 1.218 | 1.976 | N/A |

## 메모리·온도·전력

| 단계 | 모델 | 조건 | sampled peak 온도 평균(°C) | sampled peak host RAM 평균(MiB) |
|---|---|---|---:|---:|
| pilot | Granite 3.3 2B | L-A | 66.933 | 2482.333 |
| pilot | Granite 3.3 2B | RR-AB | 63.917 | 2469.787 |
| pilot | Granite 3.3 2B | RR-ABCD | 64.567 | 2489.357 |
| pilot | Qwen2.5 1.5B | L-A | 65.467 | 1937.463 |
| pilot | Qwen2.5 1.5B | RR-AB | 62.567 | 1910.760 |
| pilot | Qwen2.5 1.5B | RR-ABCD | 63.133 | 1932.200 |
| main | Granite 3.3 2B | L-A | 68.490 | 2496.698 |
| main | Granite 3.3 2B | RR-AB | 68.500 | 2508.452 |
| main | Granite 3.3 2B | RR-ABCD | 67.500 | 2496.428 |
| main | Granite 3.3 2B | RR-CD | 67.920 | 2138.262 |
| main | Granite 3.3 2B | S-A | 68.560 | 2498.438 |
| main | Granite 3.3 2B | S-B | 65.400 | 2145.068 |
| main | Granite 3.3 2B | S-C | 68.990 | 2137.146 |
| main | Granite 3.3 2B | S-D | 63.820 | 2133.614 |
| main | Qwen2.5 1.5B | L-A | 68.830 | 1939.076 |
| main | Qwen2.5 1.5B | RR-AB | 68.120 | 1936.602 |
| main | Qwen2.5 1.5B | RR-ABCD | 65.580 | 1938.216 |
| main | Qwen2.5 1.5B | RR-CD | 67.670 | 1564.878 |
| main | Qwen2.5 1.5B | S-A | 68.620 | 1943.130 |
| main | Qwen2.5 1.5B | S-B | 64.380 | 1574.886 |
| main | Qwen2.5 1.5B | S-C | 68.650 | 1563.840 |
| main | Qwen2.5 1.5B | S-D | 63.560 | 1564.806 |

RAM 표는 run마다 참여 노드 중 가장 큰 host 사용량 sample을 취해 평균한 값이며 cluster 합계 또는 모델 전용 RSS가 아니다. 온도는 관측된 센서 중 최고값이다. RR 메모리는 per-node 표를 run_metrics.csv에서 확인한다. Worker10초 cached telemetry를 Controller1초 간격으로 읽어 sampled peak가 실제 순간 peak를 놓칠 수 있다. 초기 smoke의 RAM/swap raw 기록은 N/A이며 본/pilot부터 기존 health probe 값을 저장했다. 전력(W), 에너지(J), 에너지 효율은 외부 센서가 없어 모두 N/A다. get_throttled와 어댑터 정격으로 소비전력을 추정하지 않았다.

## 실패 및 해석 한계

- 최초 warmup 409는 stream owner/fencing header 누락이었다.
- suite 결과가 먼저 쓰일 때 live child의 cleanup을 기다리지 않던 recovery 경쟁으로 job이 취소·격리됐다.
- GGUF canonical metadata와 raw 문자열 hash 혼용으로 exact 입력 준비가 실패했다.
- async 모델 목록 조회가 inference lock을 기다리며 stream event loop를 막는 교착으로 요청 중단/cleanup failure가 발생했다. managed Worker만 종료하고 process/model/port 증거로 reconcile했다.
- 이후 고정 Worker source의 smoke8개는16/16 성공. 초기 실패4개를 좋은 수치로 교체하지 않았다. 이후 pilot/main의 실패는 failures.csv와 원본 경로에 별도 보존한다.

한국어 공개 prompt 하나만 사용했다. Qwen의 exact 입력은60, Granite94토큰으로 다르다. 출력 cap128은 실제 생성128개를 보장하지 않는다. 출력 token 수는 llama_cpp_tokenize 재토큰화 proxy이며 output_tokens_exact=false다. 출력 길이와 EOS는 responses/measurements 원본에 남겼다. 모델별 속도로 정확도 또는 품질 순위를 주장하지 않는다.

main cell당 n=5, pilot n=3으로 탐색적 비교다. cell_summary의 CI는 run-level 평균에 대한 t interval이며 작은 표본/분포 가정을 가진다. 요청8개를 독립 run8회로 세지 않는다. run당 pilot4/main8 요청의 p95는 매우 작은 표본의 보간 percentile이며 안정적인 tail latency 추정이 아니다. 같은 보드·실장비4대를 고정했고 OS/커널·swap 차이와 시간/온도 변동이 섞여 있으므로 homogeneous cluster의 일반적 확장 법칙으로 해석하지 않는다. warmup 후 implicit prefix/KV cache 재사용을 허용한 warm/as-served 측정이다. cold start 성능, 긴 입력, 다양한 prompt, 정확도는 평가하지 않았다.

## 그래프

![Pilot performance](./figures/pilot_performance.png)
![Pilot resources](./figures/pilot_resources.png)
![Main performance](./figures/main_performance.png)
![Main resources](./figures/main_resources.png)

## 재현 및 원본 경로

- study: `.`
- 원본: `<private-checkout>/.run/cluster/results/<run_id>/`
- job: `<private-checkout>/.run/controller/jobs/<job_id>.json`
- 정확한 ID/경로: run_metrics.csv, all_attempts.json, raw_integrity.csv
- frozen plan/policy: pilot_plan.json, main_plan.json(생성 후), execution_policy.json, campaign_identity.json
- 조작/재개: REPRODUCE.md, HANDOFF.md

공유 보고서에는 사설 IP·계정·비밀을 포함하지 않았다. private/ 원본과 run/job 경로는 접근을 제한한 로컬 evidence다.

## 공개 자료 안내

이 폴더의 CSV/JSON은 원문 입력·응답, 접속정보, 운영 로그와 개인 경로를 제외한 파생 자료입니다. 원래 run/job ID와 실패·미관측 상태는 유지했습니다. 로컬 원본·운영 파일 참조는 공개 파일 다운로드 링크가 아닙니다. 전체 파일 목록과 SHA-256은 상위 MANIFEST.json을 확인하세요.
