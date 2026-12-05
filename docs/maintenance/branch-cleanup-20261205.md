# llm-cluster-benchmark 브랜치 정리 · 2026-12-05

12월 5일에 시작해 12월 6일(KST)에 통합을 마쳤다. 최초 원격 브랜치 **7개 → 1개**. 정리 대상 6개를 삭제하고 기본 브랜치 `main`을 남겼다. 시작점은 `49bda2e`, 통합 PR은 [#3](https://github.com/Phjrab/llm-cluster-benchmark/pull/3), [#4](https://github.com/Phjrab/llm-cluster-benchmark/pull/4) 순이다. 표의 SHA는 원격 삭제 직전 tip이다.

| 브랜치 | 분류 | 조치 | 백업 태그 | 관련 PR | 근거 |
|---|---|---|---|---|---|
| `main` | 기본 | 유지 | — | #3, #4 | 각 PR을 merge commit으로 병합해 원래 커밋의 계보를 보존했다. |
| `codex/current-source-pilot-v6` | MERGED | 삭제 | `archive/codex/current-source-pilot-v6` | — | `ba5bbce`가 시작 시점부터 main의 조상. 고유 커밋 0개. |
| `hardware/cluster-stack-cad-20261003` | EQUIV (트리 동일) | 삭제 | `archive/hardware/cluster-stack-cad-20261003` | [#2](https://github.com/Phjrab/llm-cluster-benchmark/pull/2) | `ff57bb2`와 squash 병합 결과 `49bda2e`의 전체 트리 SHA가 `fab5168596166948b945fe578161fbd6c27dc1a3`으로 동일하다. 개별 커밋의 patch-id는 달랐다. |
| `codex/ui-llm-cluster-research-lab` | CONTAINED → MERGED | #3에 포함 후 삭제 | `archive/codex/ui-llm-cluster-research-lab` | #3 | `537fc84`가 기존 운영 브랜치 tip `186dc69`의 조상이다. |
| `codex/operational-observability-hardening` | CONTAINED → MERGED | 기존 PR 병합 후 삭제 | `archive/codex/operational-observability-hardening` | #3 | 원래 tip `186dc69`에서 Jetson tip `dd6cf0e`까지 두 커밋 fast-forward했다. |
| `codex/jetson4-medical-prepare` | OPEN → MERGED | #3으로 병합 후 삭제 | `archive/codex/jetson4-medical-prepare` | #3 | `dd6cf0e`는 최초 main보다 26커밋 앞섰고, UI와 운영 브랜치를 모두 포함했다. |
| `codex/publish-benchmark-results-20261128` | OPEN → MERGED | 기존 PR 최신화·병합 후 삭제 | `archive/codex/publish-benchmark-results-20261128` | #4 | 원래 tip `ee4422a`는 51개 파일을 바꾼 단일 커밋이다. #3 병합 후 main을 병합한 tip은 `ba149ba`이다. |

기존 두 draft PR을 그대로 사용했다. #3의 main 병합 SHA는 `f560dad`, #4는 `1933f0a`이다. #4에 main을 반영할 때 두 작업이 함께 수정한 파일은 README 하나였고 Git이 서로 다른 줄을 자동 병합했다. 원래 결과 커밋과 최신화 후 결과 디렉터리의 트리 SHA도 `ea67ff76534ec3237acfd19ec3d64c86cdac3930`으로 같았다. 기존 결과 링크를 포함했고 요청된 README 일괄 개정은 별도 단계로 남겼다.

삭제할 때마다 `archive/<브랜치>`를 원격에 먼저 push했다. 삭제 직전에 원격 태그와 브랜치의 SHA 일치, 열린 PR의 head·base 사용 여부, main 조상 관계(또는 CAD의 트리 동등성)를 확인했다. 삭제는 확인한 SHA를 고정하는 Git lease를 사용했다. 기존 PR의 **통합 전** tip도 `archive/pre-consolidation-20261205/codex/operational-observability-hardening`과 `archive/pre-consolidation-20261205/codex/publish-benchmark-results-20261128`에 보관했다.

이 보고서는 [PR #5](https://github.com/Phjrab/llm-cluster-benchmark/pull/5)로 제출했다. 보고서용 임시 브랜치 `chore/branch-cleanup-report-20261205`는 최초 7개 정리가 끝난 뒤 생성했다. 이 브랜치의 백업 태그는 `archive/chore/branch-cleanup-report-20261205`이다.

## 이번에 수행한 오프라인 검사와 CI

- #3 `dd6cf0e`에서 Linux quality gate, macOS controller gate, Browser E2E가 통과했다. [PR 실행](https://github.com/Phjrab/llm-cluster-benchmark/actions/runs/47532818510) · [push 실행](https://github.com/Phjrab/llm-cluster-benchmark/actions/runs/47532815329)
- 같은 Jetson tip에서 로컬 Python 회귀 796개와 Chromium E2E 44개가 통과했다. 첫 Python 실행의 루프백 바인딩 오류 3건과 Hugging Face 로그인 상태 검사 오류 1건은 로컬 루프백을 허용하고 빈 오프라인 캐시를 사용한 전체 재실행에서 해소됐다. Python 컴파일, 저장소 검증(20 JSON·72 formal cells·13 pinned actions·7 shell scripts), 셸 7개의 문법·ShellCheck, wheel 빌드·설치, 패키징 검사 3개와 루프백 macOS Controller 수명주기도 통과했다.
- #4 `ba149ba`에서 위 세 CI 검사가 통과했다. [PR 실행](https://github.com/Phjrab/llm-cluster-benchmark/actions/runs/47533313005) · [push 실행](https://github.com/Phjrab/llm-cluster-benchmark/actions/runs/47533309432)
- #4 최신화 후와 병합된 main에서 `python3 docs/benchmark-results/2026-10/verify.py`를 실행했다. 공개 파일 48개의 SHA-256·크기, 상대 링크, 비공개 필드 및 패턴, 실패·미기록 분모와 의료 실행 ID가 검사를 통과했다. 원본 53개 파일의 해시는 저장된 발행 기록이다. 이번에 다시 계산한 해시는 공개 사본 기준이다. [검증기](https://github.com/Phjrab/llm-cluster-benchmark/blob/main/docs/benchmark-results/2026-10/verify.py)

## 저장된 실장비 측정 기록

2026년 10월 14~24일에 수집한 탐색적 측정이다. 이번 브랜치 정리에서 Pi·Jetson 접속이나 추론 재실행은 수행하지 않았다. [결과 모음](https://github.com/Phjrab/llm-cluster-benchmark/tree/main/docs/benchmark-results/2026-10)

| 결과군 | 저장된 범위와 결과 | 근거 |
|---|---|---|
| Raspberry Pi 5 네 대 | 본 측정 80/80회 완료, 요청 640건 기록. pilot 18회 완료와 초기 실패·취소는 별도 집계했다. | [실행별 CSV](https://github.com/Phjrab/llm-cluster-benchmark/blob/main/docs/benchmark-results/2026-10/pi4/run_metrics.csv) |
| Jetson 두 대 v2 | 본 trial 30회 중 29회 완료·1회 실패. 요청 240건 계획, 237건 기록, 236건 성공·1건 실패·3건 미기록. | [실행별 CSV](https://github.com/Phjrab/llm-cluster-benchmark/blob/main/docs/benchmark-results/2026-10/jetson2/run_metrics.csv) |
| Jetson 두 대 v1 | 메모리 할당 실패 후 안전 중단, 본 trial 0/30회. | [중단 기록](https://github.com/Phjrab/llm-cluster-benchmark/blob/main/docs/benchmark-results/2026-10/jetson2-v1-safety-stop/REPORT.md) |
| J4 한 대 의료 텍스트 | 3모델 × 한국어 40문항 = 본 결과 120회. 신규 본 측정 96회에 기존 24회를 재사용했다. 신규 입력 검증 96회는 따로 집계했다. | [작업 이력](https://github.com/Phjrab/llm-cluster-benchmark/blob/main/docs/benchmark-results/2026-10/medical/jobs.json) · [측정 결과](https://github.com/Phjrab/llm-cluster-benchmark/blob/main/docs/benchmark-results/2026-10/medical/run_metrics.json) |

## 보류

브랜치 정리 관련 보류 및 사용자 결정 사항은 없다. Jetson 4대 의료 준비 스냅샷은 `NOT_RUN`이며 실행과 요청 목록이 비어 있다. 4대 의료 성능 검증, 임상 검토와 정식 승인은 이번 병합으로 상태가 바뀌지 않았다. [준비 상태 파일](https://github.com/Phjrab/llm-cluster-benchmark/blob/main/docs/followups/jetson4-medical/RESULTS_NOT_RUN.json)
