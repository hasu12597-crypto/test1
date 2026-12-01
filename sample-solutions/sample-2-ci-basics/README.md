# Sample 2: CI 파이프라인 기초

## 구현 내용

- `.github/workflows/ci.yml`을 추가했다.
- `push`와 `pull_request` 이벤트에서 자동 실행된다.
- 단일 Job에서 Python 3.10을 설정하고 Ruff를 설치한 뒤 린트를 실행한다.
- 워크플로 실행 결과에서 초록색 성공 로그를 확인한다.

## 체크리스트

- [x] YAML 파일 작성
- [x] `push` 및 `pull_request` 트리거 설정
- [x] Python 3.10 단일 환경 구성
- [x] Ruff 설치 및 실행
- [ ] Actions 실행 링크 제출
