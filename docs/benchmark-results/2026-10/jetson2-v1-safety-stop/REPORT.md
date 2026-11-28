> 2026년 10월 측정 당시의 기록입니다. 2026-11-28 공개용 사본이며 현재 장비 상태를 뜻하지 않습니다. 원본은 수정하지 않았습니다.

# Jetson Worker1·2 모델 테스트 — BLOCKED

갱신: 2026-10-16T11:07:40.447353+09:00

Pi study와 별도인 exploratory 측정이다. Orin Nano Super8GB 두 대, Ubuntu22.04.5/Python3.10.12/CUDA llama-cpp-python0.3.20. L4T01=R36.4.7,02=R36.5.2이며 동질 환경으로 간주하지 않는다. Mac은 Controller이며 RPC는 포함하지 않는다.

## 실행량

4 smoke run/8 measured requests와 두 모델×5조건×독립3회=30 test run/240 measured requests/warmup36이 계획이다. 실제 완료량은 아래 coverage와 run_metrics.csv를 확인한다.

```json

[
  {
    "stage": "test",
    "planned": 30,
    "started": 0,
    "completed": 0,
    "failed": 0,
    "pending": 30,
    "status": "not_started"
  }
]

```

## 실측 성능

TTFT/E2E는 독립 run별 p50/p95 평균이다. 요청 성공률의 분모와 모든 실패는 원본·CSV에 보존한다. 출력 token/s는 재토큰화 proxy다.

| 모델 | 조건 | 완료 n | TTFT p50/p95(s) | E2E p50/p95(s) | 요청/s | proxy token/s | 성공률 |

|---|---|---:|---:|---:|---:|---:|---:|

| 두 모델 | 아직 실측 완료 없음 | 0 | N/A | N/A | N/A | N/A | N/A |

## 메모리·온도

| 모델 | 조건 | sampled peak 온도 평균(°C) | sampled peak host RAM 평균(MiB) |

|---|---|---:|---:|

RAM은 참여 노드 중 최대 host 사용량 sample의 run별 평균이며 모델RSS/cluster합계/독립 VRAM이 아니다. Jetson의 unified memory와10초 cached telemetry의 한계를 유지한다. 외부 전력 센서가 없어 전력·에너지·에너지 효율은 N/A다.

## 분산·통계·해석 한계

RR-AB 처리량 비는 사전 고정된 J1 C4(L-A)를 baseline으로 scaling.csv에 저장한다. J2 C4(L-B)도 별도로 측정한다. n=3 run-level t CI와 bootstrap ratio CI는 작은 탐색 표본이며 run당8 요청의 p95는 안정적인 tail 추정이 아니다. 모델 품질·정확도는 측정하지 않았다. 단일 공개 prompt와 warm/as-served cache 조건이다.

Pi 결과와 모델 artifact/prompt/context/output cap은 같지만 CUDA/OpenBLAS, threads6/4, GPU layers30/0, OS/전력 모드/반복 수가 달라 순수 GPU 효과로 주장하거나 같은 cell로 pooling하지 않는다.

## 재현·원본

Study: `.`. policy/identity/freeze 및 sweeps manifest를 확인한다. Raw: `<private-checkout>/.run/cluster/results/<run_id>/`. 실제 IDs/경로는 run_metrics.csv/all_attempts.json/raw_integrity.csv. 실패는 failures.csv와 private 로그에 보존한다.

source/runtime/exact artifact 준비·4 CUDA smoke가 실제 성공한 뒤에만 test를 시작한다. 전체 job 동시성1, 자동 retry0. 기존 formal gate와 Pi 원본을 바꾸지 않는다.

## Controller 검증 오류와 재개 이력

첫 CUDA smoke는 completed/2요청 성공/cleanup released였으나 Pi 전용 measurement_quality 필드를 Jetson에도 필수로 읽어 Controller가 KeyError로 중단했다. 원본 성공 run을 재실행하지 않고 검증 코드를 최소 수정했다. Jetson에서 해당 필드 미지원은 N/A로 보존하며 clean으로 만들어 넣지 않는다. 명시된 비정상 quality, 요청 성공률, telemetry 오류 및 기존 source/runtime/model/kernel/전력 모드/cleanup gate는 각각 검사한다. 중단 당시 다른 프로젝트 서비스는 복구 및 health200을 확인했고, 사용자의 기존 승인에 따라 이번 재개 동안 일시 중단하고 종료 시 복구한다. 원본 오류와 수정 전 코드는 private/recovery-20261015-2217/에 보존했다. 재개 상세: recovery-note-20261015.json.

## 최신 안전 중단 — 2026-10-16

Qwen CUDA smoke는 두 Jetson 모두 성공했다(2run/4요청). Granite J1 load에서 NvMap memory allocation error12(ENOMEM)가 발생했고 factory GPU layers가30에서18로 줄어 원래 조건과 달라진 것을 runner가 거부했다. 실패 run20261015_221825_0a9e87은 보존했다. Smoke2완료/1실패/1미실행, 본 test0/30. 현재 hardware job과 lease0이며 다른 프로젝트 서비스는 복구 신원 및 HTTP health200을 다시 확인했다. device allocation OOM은 확인됐으나 kernel OOM killer 발생은 별도 입증되지 않았다. 사용자의 OOM 중단 기준에 따라 자동 재실행하지 않는다. 원래 after_pi.py 재실행은 안전한 재개 방법이 아니다. 후속은 별도 revision/고정 설정/새 smoke admission이 필요하며 v1과 pooling하지 않는다. 근거: safety-stop-20261016.json, private/granite-load-diagnostic-20261016.json.

## 공개 자료 안내

이 폴더의 CSV/JSON은 원문 입력·응답, 접속정보, 운영 로그와 개인 경로를 제외한 파생 자료입니다. 원래 run/job ID와 실패·미관측 상태는 유지했습니다. 로컬 원본·운영 파일 참조는 공개 파일 다운로드 링크가 아닙니다. 전체 파일 목록과 SHA-256은 상위 MANIFEST.json을 확인하세요.
