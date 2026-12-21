# 기여 안내

이 저장소는 "C2S-Scale 같은 단일세포 언어 모델이 담도계암에서 얼마나 믿을 만한가"를 누구나 다시 돌려 볼 수 있는 숫자로 쌓는 곳입니다. 코드 한 줄, 실행 결과 하나, 틀린 점 지적 하나 모두 환영합니다.

*English speakers: issues and pull requests in English are welcome. See [README.en.md](README.en.md).*

## 생물학을 몰라도 할 수 있는 일

- 다른 GPU나 다른 양자화 설정으로 돌린 결과 올리기
- 세포 문장 길이(`--n-genes 100 / 500 / 1000`)를 바꿔 돌리고 정확도 변화 보고하기
- Windows, macOS에서 실행해 보고 막힌 곳 알려 주기
- 문서 고치기, 영어 번역 다듬기

## 생물학 지식이 있으면 더 좋은 일

- [labels.py](src/c2s_biliary/labels.py)의 분류 규칙 검토. 예: "basal cell"을 상피세포로 인정하는 게 맞는지
- 담낭암, 간외 담도암 데이터셋 추가 (아래 "데이터셋 추가하기")
- 저자 라벨이 없는 데이터셋에 마커 유전자로 정답 붙이기
- 종양세포와 정상 상피세포를 구분하는 평가 설계

## 개발 환경

```bash
git clone https://github.com/HanJaemin-kr/c2s-biliary-bench.git
cd c2s-biliary-bench
python -m venv .venv
.venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

테스트는 GPU나 모델 없이 몇 초 안에 끝납니다. 모델 실행은 README의 "실행 방법"을 보세요.

## 코드 구조

| 파일 | 하는 일 |
|---|---|
| `src/c2s_biliary/geo.py` | GSE125449를 받아 AnnData로 불러오기 |
| `src/c2s_biliary/sentences.py` | 발현 행렬을 세포 문장으로 바꾸기 |
| `src/c2s_biliary/prompts.py` | 모델 카드의 프롬프트 형식, 답변 정리 |
| `src/c2s_biliary/select.py` | 모델에 보낼 세포 고르기 |
| `src/c2s_biliary/model.py` | 모델 불러오기, 배치 생성 |
| `src/c2s_biliary/labels.py` | 데이터셋 라벨과 모델 답을 6개 분류로 맞추기 |
| `src/c2s_biliary/metrics.py` | 정확도, F1, 혼동 행렬 |
| `scripts/01~03` | 받기, 예측, 채점 |

## 새 실행 결과 올리기

1. `scripts/02_predict.py`를 원하는 설정으로 돌립니다. `--out results/<이름>.csv`로 파일 이름을 정하세요.
2. `scripts/03_evaluate.py --predictions results/<이름>.csv`로 채점합니다.
3. 나온 CSV들을 `docs/results/<이름>/` 폴더에 넣습니다. 파일 형식은 [docs/results/README.md](docs/results/README.md)에 있습니다.
4. 풀 리퀘스트 본문에 아래를 적어 주세요.
   - 모델 이름과 양자화 방식
   - `02_predict.py`에 준 인자 전체
   - GPU, 걸린 시간
   - `torch`, `transformers` 버전
   - 이 저장소의 커밋 해시

같은 설정의 결과가 이미 있어도 괜찮습니다. 다시 돌려서 같은 숫자가 나오는지 확인하는 것도 기여입니다.

## 분류 규칙 고치기

모델의 답은 자유로운 글이라 [labels.py](src/c2s_biliary/labels.py)의 키워드 규칙으로 분류합니다. 규칙을 바꾸면 점수가 바뀌므로 다음을 지켜 주세요.

1. `*_raw_answers.csv`에서 실제로 나온 답을 근거로 삼습니다.
2. `tests/test_core.py`의 `test_coarse_from_prediction`에 그 답을 예시로 추가합니다.
3. 풀 리퀘스트에 바꾸기 전과 후의 점수를 함께 적습니다.
4. 계통이 분명하지 않은 답(예: "progenitor cell")을 맞은 것으로 치는 변경은 엄격 점수에 넣지 않습니다.

## 데이터셋 추가하기

새 데이터셋은 `geo.py`처럼 AnnData 하나를 돌려주는 로더로 만듭니다. 필요한 것은 다음과 같습니다.

| 위치 | 내용 |
|---|---|
| `X` | 세포 × 유전자 행렬. 원시 카운트면 충분합니다 (세포 안의 순위만 씁니다) |
| `var["symbol"]` | 유전자 심볼 (HGNC). 세포 문장에 이 이름이 들어갑니다 |
| `obs["cell_type"]` | 정답으로 쓸 세포 종류 라벨 |
| `obs["cancer_type"]` | 암 종류 (예: `iCCA`, `GBC`) |
| `obs["sample"]` | 샘플 또는 환자 id |

그리고 `labels.py`에 그 데이터셋의 라벨을 6개 분류로 옮기는 표를 추가합니다.

지켜야 할 것:

- 데이터 파일은 저장소에 넣지 않습니다. 공개 저장소에서 받는 코드만 넣습니다.
- 접근 신청이 필요한 데이터, 환자를 식별할 수 있는 데이터는 다루지 않습니다.
- 정답 라벨의 출처를 README에 적습니다. 논문 저자가 붙인 것인지, 직접 붙인 것인지가 결과 해석에 중요합니다.
- 로더에는 작은 가짜 파일로 도는 테스트를 붙입니다 (`test_geo_load_aligns_labels_and_orientation` 참고).

## 풀 리퀘스트 전에

- `pytest`가 통과하는지 확인합니다.
- 결과를 말할 때는 숫자와 그 숫자가 나온 조건을 함께 적습니다.
- 확인하지 못한 것은 확인하지 못했다고 적습니다.

## 이 저장소가 하지 않는 일

- 환자 개인의 진단이나 치료 추천
- 실험으로 확인되지 않은 예측을 치료 단서로 내세우는 일

모델이 내놓는 답은 가설입니다. 실험할 수 있는 연구자와 협업하고 싶다면 이슈를 열어 주세요.
