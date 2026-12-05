# LLM Cluster Benchmark

macOS Controller가 NVIDIA Jetson 및 Raspberry Pi Worker를 관리하고, 재현 가능한
LLM benchmark를 실행·보존·비교하는 프로젝트입니다. Controller는 inference
participant가 아니며 GGUF 모델이나 CUDA/OpenBLAS runtime을 로드하지 않습니다.

여러 장치에서 같은 모델을 비교할 때 설정·실패·측정 경고를 결과와 함께 보존해야
재현 가능한 해석이 가능합니다. Controller는 Worker 등록, 실험 구성, durable
job과 결과 조회를 맡고, 실제 GGUF 추론은 플랫폼별 Worker가 수행합니다.
기본 비교는 Jetson끼리 또는 Raspberry Pi끼리 진행하며, 혼합 장치 RPC는
별도의 탐색적 경로입니다.

## 현재 상태와 실측 결과

Dashboard에서 Worker 등록, 실험 구성, Sweep 진행 상황과 실패 기록을 관리할 수 있습니다. Jetson 의료 텍스트용 프롬프트·계획·오프라인 평가 도구도 포함합니다. Jetson 4대용 준비 스냅샷의 실행 목록은 비어 있고, 정식 실험과 임상 검토는 대기 중입니다. [운영 가이드](docs/operations-and-research-guide.md) · [의료 벤치마크 사용 안내](docs/followups/jetson4-medical/USER_GUIDE.md) · [준비 상태](docs/followups/jetson4-medical/RESULTS_NOT_RUN.json)

아래는 2026년 10월 14~24일의 탐색적 실장비 기록입니다. 장비 구성과 모델별 조건은 각 연구의 보고서에 있습니다. [실측 결과 모음](docs/benchmark-results/2026-10/README.md)

| 장비와 범위 | 저장된 본 측정 결과 | 근거 |
|---|---|---|
| Raspberry Pi 5 8GB 네 대 | 80/80회 완료, 요청 640건 기록. Pilot 18회 완료는 별도 집계했습니다. | [실행별 CSV](docs/benchmark-results/2026-10/pi4/run_metrics.csv) |
| Jetson Orin Nano Super 두 대, v2 | 30회 중 29회 완료·1회 실패. 요청 240건 중 237건을 기록했습니다. 236건 성공, 1건 실패, 3건 미기록. | [실행별 CSV](docs/benchmark-results/2026-10/jetson2/run_metrics.csv) |
| Jetson 두 대, 이전 v1 | 모델 로딩 중 메모리 할당 실패로 중단해 본 측정은 0/30회입니다. | [중단 기록](docs/benchmark-results/2026-10/jetson2-v1-safety-stop/REPORT.md) |
| Jetson J4 한 대, 한국어 의료 텍스트 | 3모델이 같은 40문항을 실행했습니다. 본 결과 120회는 신규 96회와 이전 측정 24회로 구성됩니다. 별도 입력 검증 96회도 기록했습니다. | [실행 이력](docs/benchmark-results/2026-10/medical/jobs.json) · [요청별 결과](docs/benchmark-results/2026-10/medical/request_metrics.json) |

저장소 루트에서 Python 표준 라이브러리로 공개 결과 파일 48개의 SHA-256, 표본 수, 실패 분모와 링크를 검증할 수 있습니다. 이 검사는 장비 연결 없이 실행됩니다. [검증기](docs/benchmark-results/2026-10/verify.py)

```bash
python3 docs/benchmark-results/2026-10/verify.py
```

정식 실험은 현재 소스의 pilot 재검증과 runtime/source 재고정을 기다립니다. v5는 29회 시도 중 28회 성공했고, v6는 13회 완료 후 중단됐습니다. Pi 전용 v7은 22회 시도 중 19회 완료해 `freeze_ready=false`입니다. 정식 matrix의 1,080회는 계획량이고 `formal_execution_allowed=false`입니다. [Pilot 및 승인 기록](docs/research/formal-gate-reconciliation.md) · [v6·v7 결과](docs/followups/sweep-context-model-rpc/H01-report.md) · [정식 실험 설정](config/research/formal_experiment_matrix.json)

```mermaid
flowchart LR
  C[macOS Controller: 구성·job·결과] --> J[Jetson Worker 그룹: CUDA 추론]
  C --> P[Raspberry Pi Worker 그룹: OpenBLAS 추론]
  J -. 별도 탐색적 RPC .- P
```

`replicated_round_robin`은 각 Worker에 전체 모델을 복제해 요청을 분배합니다.
`model_parallel_rpc`는 한 모델 계산을 여러 Worker가 나누는 별도 전략입니다.
Broadcast의 `physical_cluster_tokens_per_s`에는 복제 응답이 모두 들어가므로
고유 사용자 처리량은 `effective_user_tokens_per_s`와
`logical_requests_per_s`로 해석합니다. 상세 조건과 결측 전력 처리 기준은
[운영·연구 해석 가이드](docs/operations-and-research-guide.md)에 있습니다.

제품 안의 AI는 Worker의 GGUF 로컬 추론입니다. 개발 과정에서 AI 도구가 어떤
설계·코드·검증을 보조했는지와 개인별 기여는 브랜치명만으로 확정하지 않습니다.
[포트폴리오 설명](docs/portfolio/overview.md)과
[증거·캡처 목록](docs/portfolio/evidence.md)에 확인 가능한 범위와 필요한
본인 확인 항목을 분리했습니다.

## Benchmark Research Lab Dashboard

개요와 Campaign은 저장된 plan의 **Experiment Matrix**를 중심으로 구성합니다.
셀에서 실제 조건·반복·실행 상태·측정 품질·연결된 run을 확인하고, Compare에서
baseline과 통제된 비교 축을 선택해 단일 그래프와 run table을 함께 봅니다.
Controller 관리 상태는 추론 Worker와 별도 표시합니다.

상단 ☀/☾ 버튼으로 **화이트·다크 모드**를 전환합니다. 처음 열면 브라우저가 감지한
시스템 테마를 따르고, 직접 선택한 모드는 브라우저에 저장됩니다. 입력·선택·비교
baseline·스윕 승인 상태를 유지하며 논문용 export는 흰 배경을 사용합니다.
[테마 검증·캡처·로컬 적용 기록](docs/ui-redesign/THEMES.md)을 참고하세요.

물리 처리량, 유효 사용자 처리량, 논리 요청 처리량과 지원되는 에너지 지표를
구분합니다. 모델·입력·측정 조건의 근거가 부족하거나 서로 호환되지 않으면
speedup은 `N/A`이며, 결측 전력은 0W로 바꾸지 않습니다. 실행 완료, 측정 품질,
데이터 출처, 연구 단계, formal gate는 각각 독립적으로 표시합니다.

아래는 2026-10-07 실제 Chromium에서 같은 **synthetic fixture**로 촬영한 UI
시연입니다. 가상 Worker와 모든 수치는 화면 검증용이며 실측 성능·연구 결과가
아닙니다. [before/after manifest](docs/ui-redesign/captures/CAPTURE_MANIFEST.csv),
[전체 Compare 화면](docs/ui-redesign/captures/after-compare-full-1440.png),
[검증과 미검증 범위](docs/ui-redesign/VALIDATION.md)에 출처를 기록했습니다.

| 저장된 plan Matrix | 조건별 Compare |
|---|---|
| ![synthetic fixture Experiment Matrix; 실장비 결과 아님](docs/ui-redesign/captures/after-matrix-1440.png) | ![synthetic fixture baseline 비교; 실측 성능 아님](docs/ui-redesign/captures/after-compare-1440.png) |

이전 UI의 [Worker 관리](docs/images/readme/02_nodes.png), [실험 설계](docs/images/readme/04_experiment_builder.png), [결과 화면](docs/images/readme/06_results.png)도 fixture로 만든 예시입니다. 브라우저 개발 검사에는 Node.js 22 이상과 프로젝트에 고정된 Playwright를 사용합니다. [개발 검사 안내](CONTRIBUTING.md) · [화면 검증 기록](docs/ui-redesign/VALIDATION.md)

## Controller 설치와 실행

macOS에 Git과 Python 3.10 이상을 준비합니다. 설치 스크립트가 Controller용 Python 패키지를 내려받아 이 저장소의 `.venv`에 설치하고 빈 Worker 목록을 만듭니다. 기존 목록이 있으면 보존합니다. Dashboard는 모델이나 Worker 없이 열 수 있습니다. [Python 요구 사항](pyproject.toml) · [설치 스크립트](scripts/setup-controller)

```bash
git clone https://github.com/Phjrab/llm-cluster-benchmark.git
cd llm-cluster-benchmark
./scripts/setup-controller
./scripts/llm-cluster start
./scripts/llm-cluster status
```

브라우저에서 기본 주소 `http://127.0.0.1:8080/`을 엽니다. 다음 명령으로 로그 확인, 재시작, 종료를 수행합니다. Worker 관리 CLI의 도움말도 같은 가상환경에서 열 수 있습니다.

```bash
./scripts/llm-cluster logs
./scripts/llm-cluster restart
./scripts/llm-cluster stop
./.venv/bin/python -m cluster.clusterctl --help
```

설치 시 `~/.local/bin/llm-cluster` 링크도 생성합니다. 이 디렉터리가 PATH에 있으면 저장소 밖에서도 `llm-cluster`를 사용할 수 있습니다.

### Study 결과의 Sweep 자동 등록

`05 · 스윕`은 기본 Controller의
`.run/controller/studies/<study_id>/sweeps/<sweep_id>/manifest.json`을 자동으로
찾아 표시합니다. 앞으로도 기존 `SweepRepository`로 이 위치에 저장하면 별도
import나 서버 재시작 없이 다음 목록 갱신 때 등록됩니다. `CLUSTER_RUNTIME_DIR`을
지정한 경우 해당 runtime의 `controller/studies/`를 사용합니다.

Study 등록은 원본 manifest·event·run 파일을 그대로 읽습니다. 상세 조건, 반복별
성공·실패, 지표, 이벤트 및 plan/결과 JSON·CSV export를 기존 Sweep 화면에서
확인할 수 있습니다. 실행은 study 전용 runner가 관리하므로 이 카드에는
Dashboard의 Start/Resume/Retry 제어를 표시하지 않으며 서버 시작 시 해당
study를 자동 재실행하지 않습니다. Dashboard Builder에서 만든 Sweep은 기존
실행·제어 방식을 유지합니다. 동일한 sweep ID를 여러 study에서 사용하지 마세요.
화면은 한 번에 한 기능만 표시하며 사이드바에서 다음 파트로 이동합니다.

- 준비 · 관리: 개요, 노드, 모델
- 실험 실행: 실험 설계, 스윕 설계·실행
- 분석 · 연구: 결과, 캠페인, 실행 간 비교, 연구 준비도

모바일에서는 상단의 **페이지 이동** 선택 메뉴를 사용합니다. `/#models`,
`/#results` 같은 직접 링크와 새로고침·뒤로/앞으로 가기를 지원합니다.
페이지 이동 중에는 실험 입력값, 모델·노드 선택과 실행 상태가 유지됩니다.
브라우저를 새로고침할 때 저장하지 않은 입력값까지 보존하는 기능은 아닙니다.

## Worker 설치

Jetson Orin 또는 Raspberry Pi 5의 ARM64 Debian/Ubuntu 계열 Linux에서 저장소를 복제한 뒤 해당 Worker 안에서 실행합니다. Jetson에는 JetPack/CUDA가 준비되어 있어야 합니다. 시스템 패키지 설치에는 root 또는 비대화형 `sudo -n` 권한이 필요합니다. [Worker 설치 코드](cluster/worker_setup.sh)

```bash
./scripts/setup-worker
```

Worker 설치기는 Python 환경과 플랫폼별 추론 의존성을 준비합니다. Jetson은 CUDA, Raspberry Pi 5는 OpenBLAS를 사용합니다. 이번 점검에서는 macOS 15와 Python 3.13에서 Controller 설치·실행을 검증하고, Worker 설치기는 셸 문법과 플랫폼 선택 코드를 확인했습니다. 장비에서 기록한 기능 검사와 추론 결과는 별도로 보존되어 있습니다. [6대 Worker 기능 검증](docs/refactor/hardware-six-worker-acceptance-20260821.md) · [10월 실행별 결과](docs/benchmark-results/2026-10/README.md)

## 저장소 구조와 기여

| 경로 | 내용 |
|---|---|
| [cluster/](cluster/) | Controller Dashboard, Worker, 벤치마크 실행기, 의료 평가와 테스트 |
| [config/research/](config/research/) | 실험 matrix, pilot 계획, 연구 승인 상태 |
| [scripts/](scripts/) | Controller·Worker 설치, Controller 실행, CI 및 분석 도구 |
| [docs/](docs/) | 운영 가이드, 실험 근거, 공개 결과와 유지보수 기록 |
| [hardware/](hardware/) | Jetson·Pi 클러스터 적층 구조의 CAD 설계 자료 |

장기 기준 브랜치는 `main`입니다. 새 작업은 최신 `main`에서 작업 브랜치를 만들고 테스트를 통과한 PR로 통합합니다. 이번에 정리한 브랜치별 복구 태그와 PR은 [브랜치 정리 기록](docs/maintenance/branch-cleanup-20261205.md)에 있습니다.

## Documentation

- [Measured Raspberry Pi / Jetson benchmark results](docs/benchmark-results/README.md)
- [Cluster operation guide](cluster/README.md)
- [Operations and research interpretation guide](docs/operations-and-research-guide.md)
- [Security policy](SECURITY.md)
- [Contributing and test guide](CONTRIBUTING.md)
- [Refactor and acceptance reports](docs/refactor/)
- [Formal experiment identity lock](docs/research/experiment-identity-lock.md)
- [Formal gate reconciliation](docs/research/formal-gate-reconciliation.md)
- [Locked research configuration](config/research/)
- [Model Library direct-download and RPC-large manual test](docs/manual/model-library-download-and-rpc-large-test.md)

## License

이 프로젝트는 [Apache License 2.0](LICENSE)으로 배포됩니다.

과거 단일 Jetson benchmark, standalone chat server, notebook, plotting script 및
historical output은 현재 제품 트리에서 제거되었습니다. 삭제 전 내용과 커밋은 Git
history에 보존되며 history rewrite 없이 복구할 수 있습니다.
