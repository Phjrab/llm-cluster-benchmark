> 2026년 10월 측정 당시의 기록입니다. 2026-11-28 공개용 사본이며 현재 장비 상태를 뜻하지 않습니다. 원본은 수정하지 않았습니다.

# Jetson Worker1·2 모델 테스트 — FINISHED_WITH_FAILURES

## 최종 결과 요약

측정은 **2026-10-16 20:21 KST 종료**, 재개16회는 모두 성공했다. 전체30개 trial은 **29완료/1실패/잔여0**, Sweep의 원래 상태는 `partial`로 보존한다. 실패 attempt를 대체하거나 재실행하지 않았다. 본 요청은 계획240개 중237개 기록/236성공/1실패/3미기록이다. 기록 기준 성공률은 **236/237=99.58%**, 계획 기준 성공 비율은 **236/240=98.33%**이며 미기록3개를 성공으로 보지 않는다. Smoke8/8은 이 본 요청 수와 분리한다.

두 Jetson RR C4 / J1 단독 C4의 요청 처리량 비는 **Qwen1.863배**(unpaired bootstrap95% CI1.809–1.917), **Granite2.067배**(1.931–2.213)다. 성공 완료 run만 사용한 탐색적 비교이며 단일 prompt·독립3회/조건·장비 OS이질성의 한계가 있다. Granite J2 C1은 중단 때문에 성공 완료 n=2다. 정확도·모델 품질·순수 GPU 효과는 평가하지 않았다.

측정 중 sampled 최고 온도는51.56°C, run별 참여 노드 최대 host RAM sample은2911.30–3530.48MiB였다. Host RAM은 모델RSS나 독립VRAM 사용량이 아니다. 전력·에너지는 외부센서 부재로N/A다. 상세 TTFT/E2E/처리량/성공률은 아래 모델·조건 표와CSV에 있다.

두 benchmark Worker 종료, active job/lease0, continuation 프로세스 종료를 확인했다. 일시 중단 서비스는 원래 command/cwd/신원 및 HTTP health200으로 복구 확인했다. 별도 재개 작업은 없다. 이전 그래프 오류는 임시 Python 경로 소실 때문이며, study의 analysis-venv에서 그림을 생성해 해결했다. 원래 오류 파일은 삭제하지 않았다. 그래프와 보고서 생성이 측정 원본이나 frozen 운영 설정을 변경하지 않았다.

최종 증거: `finalization.json`, `continuation_integrity_report.json`, `private/resume-20261016/completion-verification.json`, `raw_integrity.csv`. 실패 job `job_sweep_a5f85d6047e96cd54c6e` / run `20261016_123743_f06ac9`는 그대로 보존한다.

갱신: 2026-10-16T22:04:46.699698+09:00

Pi study와 별도인 exploratory 측정이다. Orin Nano Super8GB 두 대, Ubuntu22.04.5/Python3.10.12/CUDA llama-cpp-python0.3.20. L4T01=R36.4.7,02=R36.5.2이며 동질 환경으로 간주하지 않는다. Mac은 Controller이며 RPC는 포함하지 않는다.

## 실행 조건

v2는 이전 v1의 device allocation OOM 뒤 사용자의 재시험 요청으로 분리한 새 cohort다. 두 모델 모두 n_gpu_layers12/n_batch128/n_ctx2048/n_threads6으로 고정한다. n_gpu_layers는 factory 전달값이며 물리 offload layer 수는 backend 미지원으로 N/A다. v1 성공·실패는 ../jetson12-model-test-2026-10-14-v1/에 보존했고 v2 통계와 pooling하지 않는다. 새 smoke도 context2048/output128로 본 테스트와 같은 메모리 조건을 검증한다.

## 실행량

4 smoke run/8 measured requests와 두 모델×5조건×독립3회=30 test run/240 measured requests/warmup36이 계획이다. 실제 완료량은 아래 coverage와 run_metrics.csv를 확인한다.

```json

[
  {
    "stage": "test",
    "planned": 30,
    "status": "partial",
    "blocked": 0,
    "cancelled": 0,
    "completed": 29,
    "failed": 1,
    "needs_reconciliation": 0,
    "pending": 0,
    "running": 0,
    "skipped": 0,
    "total": 30,
    "terminal": 30
  }
]

```

## 실측 성능

TTFT/E2E는 독립 run별 p50/p95 평균이다. 요청 성공률의 분모와 모든 실패는 원본·CSV에 보존한다. 출력 token/s는 재토큰화 proxy다.

| 모델 | 조건 | 완료 n | TTFT p50/p95(s) | E2E p50/p95(s) | 요청/s | proxy token/s | 성공률 |
|---|---|---:|---:|---:|---:|---:|---:|
| Granite 3.3 2B | L-A | 3 | 22.7759/43.7310 | 53.5594/58.1302 | 0.0720 | 5.1140 | 1.0000 |
| Granite 3.3 2B | L-B | 3 | 22.1964/40.7759 | 47.3754/64.4077 | 0.0792 | 5.6264 | 1.0000 |
| Granite 3.3 2B | RR-AB | 3 | 1.7868/15.5365 | 25.5945/37.5437 | 0.1489 | 10.5732 | 1.0000 |
| Granite 3.3 2B | S-A | 3 | 0.3747/1.2490 | 15.6847/16.5240 | 0.0631 | 4.4824 | 1.0000 |
| Granite 3.3 2B | S-B | 2 | 0.2821/1.1299 | 13.9198/15.1970 | 0.0718 | 5.1001 | 0.9524 |
| Qwen2.5 1.5B | L-A | 3 | 25.4708/46.3190 | 59.0864/70.3219 | 0.0651 | 8.3305 | 1.0000 |
| Qwen2.5 1.5B | L-B | 3 | 27.2037/46.5119 | 56.8064/74.7785 | 0.0667 | 8.5438 | 1.0000 |
| Qwen2.5 1.5B | RR-AB | 3 | 4.6705/19.4799 | 31.9008/50.5355 | 0.1212 | 15.5190 | 1.0000 |
| Qwen2.5 1.5B | S-A | 3 | 0.1356/0.7074 | 18.8071/20.0677 | 0.0532 | 6.8107 | 1.0000 |
| Qwen2.5 1.5B | S-B | 3 | 0.1271/0.7567 | 16.9280/18.3376 | 0.0588 | 7.5292 | 1.0000 |

## 메모리·온도

| 모델 | 조건 | sampled peak 온도 평균(°C) | sampled peak host RAM 평균(MiB) |
|---|---|---:|---:|
| Granite 3.3 2B | L-A | 46.1767 | 3462.4933 |
| Granite 3.3 2B | L-B | 51.1367 | 3087.2933 |
| Granite 3.3 2B | RR-AB | 49.4233 | 3501.7400 |
| Granite 3.3 2B | S-A | 46.3733 | 3474.7267 |
| Granite 3.3 2B | S-B | 50.9700 | 3144.5000 |
| Qwen2.5 1.5B | L-A | 44.9567 | 3385.9733 |
| Qwen2.5 1.5B | L-B | 50.4800 | 3051.9233 |
| Qwen2.5 1.5B | RR-AB | 49.4900 | 3429.2100 |
| Qwen2.5 1.5B | S-A | 45.7400 | 3456.1967 |
| Qwen2.5 1.5B | S-B | 50.8633 | 3046.4000 |

RAM은 참여 노드 중 최대 host 사용량 sample의 run별 평균이며 모델RSS/cluster합계/독립 VRAM이 아니다. Jetson의 unified memory와Worker 원본 telemetry의 한계를 유지한다. 외부 전력 센서가 없어 전력·에너지·에너지 효율은 N/A다.

## 분산·통계·해석 한계

RR-AB 처리량 비는 사전 고정된 J1 C4(L-A)를 baseline으로 scaling.csv에 저장한다. J2 C4(L-B)도 별도로 측정한다. n=3 run-level t CI와 bootstrap ratio CI는 작은 탐색 표본이며 run당8 요청의 p95는 안정적인 tail 추정이 아니다. 모델 품질·정확도는 측정하지 않았다. 단일 공개 prompt와 warm/as-served cache 조건이다.

Pi 결과와 모델 artifact/prompt/context/output cap은 같지만 CUDA/OpenBLAS, threads6/4, GPU factory layers12/0, OS/전력 모드/반복 수가 달라 순수 GPU 효과로 주장하거나 같은 cell로 pooling하지 않는다.

## 재현·원본

Study: `.`. policy/identity/freeze 및 sweeps manifest를 확인한다. Raw: `<private-checkout>/.run/cluster/results/<run_id>/`. 실제 IDs/경로는 run_metrics.csv/all_attempts.json/raw_integrity.csv. 실패는 failures.csv와 private 로그에 보존한다.

source/runtime/exact artifact 준비·4 CUDA smoke가 실제 성공한 뒤에만 test를 시작한다. 전체 job 동시성1, 자동 retry0. 기존 formal gate와 Pi 원본을 바꾸지 않는다.

![Performance](./figures/test_performance.png)

![Resources](./figures/test_resources.png)

## 중단·복구 이력 — 2026-10-16 18:55 KST 당시

본 테스트는 13/30 run 완료, 14번째 backend job 실패, 16 run 미실행이다. Sweep에는 실패 trial이 needs_reconciliation으로 남아 있다(별도의 추가 실패가 아니다). 실패 job은 `job_sweep_a5f85d6047e96cd54c6e`, run은 `20261016_123743_f06ac9`다. Jetson2 Granite 단독 run에서 urlopen timeout과 telemetry gap이 발생했다. 원인은 아직 확정하지 못했다. 관찰한 v2 Worker 로그와 커널 기록에서는 새로운 allocation failure나 kernel OOM 흔적을 찾지 못했다.

실패 run은 계획8요청 중5요청 기록(4성공/1실패), 3요청 미기록이다. 전체 시작된14 run은 계획112요청 중109기록/108성공/1실패/3미기록이다. 기록된 요청 기준 성공률108/109와 시작된 run의 계획 요청 기준108/112를 구분한다. 16 run은 시작하지 않았으며, 전체240요청 측정 완료로 해석하지 않는다. 실패와 원본은 보존했고 재실행하지 않았다.

잔여 모델 unload와 Worker ownership release를 실제 확인한 후 기존 JobService API로 격리 lease를 reconciled/released 처리했다. 두 benchmark Worker를 관리 신원 검사로 종료했고, 다른 프로젝트 서비스는 원래 argv/cwd로 복구한 뒤 신원과 HTTP health200을 확인했다. 현재 active hardware job/lease는0이다. 중단 당시 정리 실패 증거는 그대로 보존했다.

이 복구 확인 당시 pipeline은 종료돼 있었고 자동 재시작·채팅 알림은 없었다. `after_pi.py`를 다시 실행하면 안 된다. 재개 시 원본 실패 trial을 실패로 보존한 lifecycle reconciliation, source/runtime/artifact와 장비 점유 재확인, 기존 frozen plan의 미실행16회만 진행하는 별도 continuation이 필요하다. 다른 프로젝트 서비스 복구 상태도 확인하고, frozen 설정이 달라지면 별도 cohort로 분리한다. 후속 재개 여부는 아래 최신 상태를 확인한다.

근거: `recovery-status-20261016.json`, `private/recovery-status-20261016.json`, `private/recovery-cleanup-health-20261016.json`, `private/reconciled-lease-20261016.json`, `private/recovery-final-verification-20261016.json`. Frozen 운영 파일 checksum도 재확인했다.

## 최신 재개 상태

사용자가 호스트 컴퓨터 재부팅으로 중단됐다고 알리고 벤치마크 재시작을 요청했다. 이는 사용자 제공 원인 설명이며 독립 검증된 장비 결함으로 해석하지 않는다. 기존13완료/1실패를 보존하고 미실행16회만 동일 frozen plan으로 이어간다. 두 장비의 exact artifact4파일·source·runtime·전력모드·메모리·온도·점유를 다시 확인하며, 기존 실제 smoke 증거와 모델 파일을 재사용한다. 실패 attempt 재실행/자동retry는 없다.

현재 상태: `FINISHED_WITH_FAILURES` / `remaining16-finished-and-service-restored`. Sweep coverage와 실제 활성 job/run ID는 아래 JSON에 있다. 진행 중에는 완료로 해석하지 않는다. 보고서는 살아 있는 continuation이 디스크에 갱신하며 채팅 자동 알림은 설정하지 않았다. 측정 종료 시 원본 감사·분석·그림을 생성하고 benchmark Worker 중지 및 일시 중단 서비스 복구/health 검증을 수행한다.

재중단 시 `continuation-process.json`의 PID/create_time/argv 및 실제 활성 job/lease를 먼저 확인한다. 실행 중이면 중복 실행하지 않는다. 프로세스가 종료됐으면 `private/resume-20261016/error.json`과 `restoration-error.json`, Sweep manifest, 실패 job/run, 서비스 복구 증거부터 확인한 뒤 남은 trial만 targeted continuation으로 이어간다. `after_pi.py` 또는 `resume_remaining.py`를 확인 없이 재실행하지 않는다. 운영 설정·plan·원본 실패는 변경하지 않는다.

실행 파일: `./resume_remaining.py`. 재개 승인/사전점검/정리 증거: `private/resume-20261016/`.

```json
{
  "updated_at": "2026-10-16T22:04:46.699698+09:00",
  "state": {
    "status": "FINISHED_WITH_FAILURES",
    "stage": "remaining16-finished-and-service-restored",
    "updated_at": "2026-10-16T11:21:12.081652+00:00",
    "automatic_retry": false,
    "automatic_chat_notification": false,
    "completed": 29,
    "failed": 1,
    "pending": 0,
    "active_jobs": 0,
    "active_leases": 0
  },
  "coverage": {
    "blocked": 0,
    "cancelled": 0,
    "completed": 29,
    "failed": 1,
    "needs_reconciliation": 0,
    "pending": 0,
    "running": 0,
    "skipped": 0,
    "total": 30,
    "terminal": 30
  },
  "sweep_status": "partial",
  "sweep_id": "jetson12-test-20261016-v2",
  "active_jobs": [],
  "process": {
    "pid": 6679,
    "created_at": 1792144794.226202,
    "command": [
      "./resume_remaining.py"
    ],
    "started_at": "2026-10-16T09:59:54.391428+00:00",
    "script": "resume_remaining.py",
    "sweep_id": "jetson12-test-20261016-v2",
    "automatic_disk_report": true,
    "automatic_chat_notification": false,
    "alive": false
  },
  "automatic_chat_notification": false
}
```


## 공개 자료 안내

이 폴더의 CSV/JSON은 원문 입력·응답, 접속정보, 운영 로그와 개인 경로를 제외한 파생 자료입니다. 원래 run/job ID와 실패·미관측 상태는 유지했습니다. 로컬 원본·운영 파일 참조는 공개 파일 다운로드 링크가 아닙니다. 전체 파일 목록과 SHA-256은 상위 MANIFEST.json을 확인하세요.
