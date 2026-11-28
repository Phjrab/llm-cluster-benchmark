# 2026년 10월 Raspberry Pi·Jetson 실측 결과

측정 기간: 2026-10-14~2026-10-24. 공개일: 2026-11-28.
각 연구의 당시 source/runtime/model identity를 유지한다. 현재 장비의 상태를
나타내는 자료가 아니며, 이번 공개 작업에서는 하드웨어 실행을 하지 않았다.

| 결과군 | 실제 범위 | 최종 상태 | 보고서 |
|---|---|---|---|
| Raspberry Pi 4대 | **Pi 5 8GB 네 대**, 2모델 × 8조건 × 독립 5회 = 본 측정 80 run | 본 측정 80완료, pilot 18완료. 별도 초기 smoke 3실패·1취소 보존 | [Pi 보고서](pi4/REPORT.md) |
| Jetson 2대 v2 | Orin Nano Super 8GB 두 대, 2모델 × 5조건 × 독립 3회 = 30 trial | **29완료·1실패**, 잔여 0. Sweep `partial` 유지 | [Jetson 보고서](jetson2/REPORT.md) |
| Jetson 의료 텍스트 | J4 한 대, 3모델 × 동일 한국어 40문항 = 본 결과 120 run | 신규 192 job 완료(입력 검증 96 + 본 측정 96), 기존 본 결과 24개 재사용 | [의료 보고서](medical/REPORT.md) |
| 이전 Jetson v1 | Qwen smoke 2완료·Granite load 1실패, 본 측정 0/30 | device allocation ENOMEM 안전 중단. v2와 pooling하지 않음 | [중단 기록](jetson2-v1-safety-stop/REPORT.md) |

Mac은 Controller로만 사용했다. 요청 동시성 C1/C4와 하드웨어 job 동시 실행 수를
구분한다. 기본 job 실행은 순차이며, RPC 성능 결과는 이 자료에 없다.

## 주요 관측

Pi의 요청 분산 C4 / A 단독 C4 처리량 비는 4대에서 Qwen2.5 **1.933배**,
Granite **1.976배**였다. Jetson 2대의 같은 비교는 Qwen2.5 **1.863배**,
Granite **2.067배**였다. 조건별 반복 수·bootstrap CI·baseline은 각 `scaling.csv`에
있다. OS, runtime, GPU 설정과 반복 수가 달라 Pi와 Jetson을 같은 cell로 합치지 않는다.

의료 본 결과는 다음과 같다. 처리량은 문항별 run 처리량의 중앙값이며, 출력
token 수는 재토큰화 값이다. 요청 성공은 정답이나 안전한 의료 답변을 뜻하지 않는다.

| 모델 / Q4_K_M | 요청 성공 | TTFT 중앙값(s) | E2E 중앙값(s) | 처리량 중앙값(tokens/s) | 출력 상한 잘림 |
|---|---:|---:|---:|---:|---:|
| Qwen2.5 1.5B Instruct | 40/40 | 1.151 | 36.156 | 6.994 | 8 |
| Qwen3 4B | 40/40 | 1.203 | 36.573 | 3.342 | 1 |
| Granite 3.3 2B Instruct | 40/40 | 1.304 | 67.384 | 4.130 | 13 |

Qwen3의 effective non-thinking은 **UNKNOWN**이다. 모델별 측정 시점과 출력 길이가
다르고 각 모델·문항당 job 1개이므로 이 표로 의료 품질 순위나 정밀한 성능
신뢰구간을 주장하지 않는다. 독립 의료 질문은 120개가 아닌 **40개**다.
엄격한 JSON/필드/숫자 평가에서 발생한 파싱 실패·오답·잘림도 그대로 유지했다.
자유 의료 답변의 임상 검토와 정식 승인은 **PENDING**이다.

Jetson v2 본 요청은 240개 계획 중 237개 기록, 236성공·1실패·3미기록이다.
기록 기준 성공률 236/237(99.58%)와 계획 기준 성공 비율 236/240(98.33%)을
구분한다. 성공 완료 run 중심의 성능 요약은 실패 run을 포함한 전체 성공률을
대신하지 않는다. 원인을 확정하지 못한 timeout은 미확정 상태로 유지했다.

## 공개 파일

- `pi4/`, `jetson2/`, `jetson2-v1-safety-stop/`: 보고서, run/cell/coverage/failure/scaling CSV,
  source/runtime/model SHA-256와 설정을 기록한 `IDENTITY.json`. 준비·smoke·pilot·본 실행은 stage로 구분한다.
- `pi4/figures/`, `jetson2/figures/`: 당시 생성한 성능·온도·메모리 그림. PNG는 byte 동일, SVG는 내용 변경 없이 행말 공백만 정리했다.
- `medical/run_metrics.json`: 중복 없는 본 결과 120개, 정확한 모델 artifact identity,
  실제 관측 성능·온도·네트워크·에너지 coverage·측정 중 메모리 sample.
- `medical/request_metrics.json`: 같은 120개 요청의 문항/run/attempt 연결, 입력 길이와
  hash, 종료 상태·잘림·평가. 입력·응답 원문은 제외했다.
- `medical/jobs.json`: 단계별 **249개 고유 job**의 이력. 초기 GPU 설정 불일치 실패 2건을
  포함한다. 검증/기능 검사/본 측정을 구분하며, 이 249개를 품질 표본 수로 사용하지 않는다.
- `medical/history/`: 초기 B0, native 입력 검증, 8문항 비교까지의 역사적 보고서.
  `paired`의 24개 본 결과는 40문항 결과에 포함되므로 더해서 집계하지 않는다.
- `medical/COHORT_SUMMARY.json`, `COHORT_RESOURCE_SUMMARY.json`, `EXECUTION_MANIFEST.json`,
  `FINAL_MODEL_CHECKSUMS.json`: 집계·고정 조건·종료 후 exact GGUF 검증.
- `SOURCE_CHECKSUMS.json`: 공개 사본 작성에 사용한 로컬 원본 파일 53개의 SHA-256.
  `MANIFEST.json`: 공개 파일 목록·SHA-256·행 수 검증 결과.

CSV의 `result_dir`은 개인 경로라 제거했고 줄바꿈은 LF로 통일했다. 나머지 기존 측정값과 ID는 유지했다.
이 공개 파생 CSV는 기존 원본 `requests.csv`의 19-column 파일을 대체하지 않으며,
로컬 원본 CSV·attempt·manifest·연구 lock은 수정하지 않았다. JSON은 필요한 필드만
선택한 공개 schema이며, 응답 journal·진단 원문·process identity·환경변수는 포함하지 않는다.
보고서의 로컬 운영 파일 참조는 공개 다운로드 링크가 아니다.

Pi/Jetson 2대 연구의 전력·에너지·효율은 외부 센서 부재로 **N/A**다.
의료 연구의 jtop 값은 기존 coverage gate를 통과한 run에만 남긴 **보드 센서** 값이다.
coverage 통과는 Qwen2.5 26/40, Qwen3 17/40, Granite 9/40이며 누락 구간은 N/A다.
외부 AC·Controller·스위치의 에너지는 측정하지 않았다.

전체 Jetson 4대 의료 연구, 8개 영어 대응 문항, 추가 모델, B2~B7 및 RPC/scaling은
완료되지 않았다. Gemma/MedGemma 라이선스 확인, J1의 이전 설정 불일치 진단,
임상 검토 및 정식 승인은 별도 잔여 항목이다. 과거 v5/v6/v7/H01/formal 결과를
이 탐색 연구로 대체하거나 재승인하지 않았다.

## 무결성 확인

저장소 root에서 다음을 실행한다. Python 표준 라이브러리만 사용하며, 네트워크나
Worker/API에 접속하지 않는다.

```sh
python3 docs/benchmark-results/2026-10/verify.py
```

검사는 공개 파일 checksum, 원문/접속정보 제외, cohort별 개수·실패 분모·재사용
관계와 상대 경로 그림 링크를 확인한다. 원래 하드웨어 실행을 재현하는 명령은 아니다.
