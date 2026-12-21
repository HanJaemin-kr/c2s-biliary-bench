# c2s-biliary-bench

담도암 단일세포 데이터로 [C2S-Scale](https://huggingface.co/vandijklab/C2S-Scale-Gemma-2-27B)(Cell2Sentence, Gemma 2 기반) 모델이 얼마나 정확한지 재 보는 프로젝트입니다.

*A small, reproducible benchmark of C2S-Scale models on biliary tract cancer single-cell RNA-seq data. The README is in Korean; the code and comments are in English.*

> **연구용입니다.** 이 저장소의 코드와 결과는 진단이나 치료 결정에 쓸 수 없습니다.

## 공개 데이터와 기여 / Public data and contributions

담도암·담낭암 공개 단일세포 데이터를 찾고, 원본 라벨과 분석 사례를 확인하고, 빠진 정보나 재현 결과를 보탤 수 있습니다.

Find public biliary tract cancer datasets, review source annotations, and contribute corrections or reproducible results.

- [공개 데이터 목록 / Public dataset catalog](catalog/README.md)
- [연구 조사·학습 노트](docs/research-notes.ko.md)
- [분석 예제 / Reproducible analysis example](docs/results/2b_all/README.md)
- [데이터·라벨 제보 / Suggest a dataset or correction](https://github.com/HanJaemin-kr/c2s-biliary-bench/issues/new?template=dataset.yml)
- [기여 방법 / Contributing](CONTRIBUTING.md)

## 왜 하나요

C2S-Scale은 CellxGene과 Human Cell Atlas의 세포 5,700만여 개로 학습한 모델입니다. 담도암은 드문 암이라 이런 모델이 담도암 세포에서도 잘 맞는지는 따로 정리된 자료가 없습니다. 이 프로젝트는 그 질문에 누구나 다시 돌려 볼 수 있는 숫자로 답하는 것이 목표입니다.

## 현재 상태

| 단계 | 상태 |
|---|---|
| 데이터 내려받기와 불러오기 | 완료. 실제 GEO 파일로 확인 |
| 세포 문장 변환, 프롬프트, 채점 | 완료. 테스트 40개 통과 |
| 2B 모델 실행 | 완료. 전체 9,752세포, RTX 5090에서 5분 30초 |
| 27B 모델 실행 | 아직 안 함 |

## 첫 결과 (2B 모델, 2026-12-21)

`vandijklab/C2S-Scale-Gemma-2-2B`, 원본 정밀도(bfloat16), 유전자 200개짜리 세포 문장, 저자 라벨이 있는 세포 전부.

| | 세포 수 | 정확도 | macro F1 | 엄격 정확도 | 엄격 macro F1 |
|---|---:|---:|---:|---:|---:|
| 간내 담도암 (iCCA) | 5,931 | 0.951 | 0.949 | **0.766** | 0.892 |
| 간세포암 (HCC) | 3,821 | 0.951 | 0.952 | 0.921 | 0.943 |

"엄격" 점수는 "progenitor cell"처럼 계통을 말하지 않는 답을 맞은 것으로 치지 않습니다.

**읽는 법**

- 면역세포와 기질세포는 두 암에서 똑같이 잘 맞습니다 (분류별 F1 0.93~0.97).
- 차이는 종양세포에서 납니다. 간세포암 종양세포는 80%가 "hepatocyte"라는 답을 받았습니다. 담도암 종양세포가 "cholangiocyte"라는 답을 받은 비율은 5%입니다.
- 담도암 종양세포(Malignant cell 1,178개)에 모델이 붙인 이름: progenitor cell 38%, basal cell 20%, enterocyte 16%, hepatocyte 8%, cholangiocyte 5%.
- 모델은 9,752개 답 가운데 한 번도 "malignant"나 "cancer"라고 답하지 않았습니다. 이 프롬프트로는 종양세포와 정상 세포를 가를 수 없습니다.
- 그래서 느슨한 점수(0.951)만 보면 두 암이 같아 보이지만, 엄격하게 채점하면 담도암이 0.766으로 간세포암 0.921보다 많이 낮습니다.

**주의.** 한 번의 실행, 한 데이터셋, 한 가지 프롬프트의 결과입니다. 채점 규칙은 첫 실행의 답을 보고 고쳤으므로 느슨한 점수는 낙관적일 수 있습니다. [2B 결과 페이지](docs/results/2b_all/README.md)에서 보고된 집계와 재실행 명령을 볼 수 있습니다. 기존 실행의 세포별 답변 파일은 저장소에서 확인할 수 없습니다.

## 데이터

[GSE125449](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE125449) (Ma 외, Cancer Cell 2019). 간암 환자 19명의 종양 단일세포 RNA 시퀀싱 데이터이고, 논문 저자들이 세포마다 붙인 종류 라벨이 함께 공개되어 있어 정답으로 씁니다.

| 저자 라벨 | 간내 담도암 (iCCA) | 간세포암 (HCC) | 채점할 때 묶는 분류 |
|---|---:|---:|---|
| T cell | 2,234 | 601 | T/NK cell |
| Malignant cell | 1,178 | 814 | epithelial/malignant |
| HPC-like | 904 | 198 | epithelial/malignant |
| TAM | 452 | 300 | myeloid cell |
| CAF | 443 | 538 | fibroblast/stromal |
| B cell | 388 | 605 | B/plasma cell |
| TEC | 332 | 765 | endothelial cell |
| unclassified | 102 | 92 | 채점에서 제외 |
| 합계 | 6,033 | 3,913 | |

같은 연구에서 나온 간세포암 세포가 함께 있어서, 담도암 점수를 같은 조건의 간세포암 점수와 비교할 수 있습니다.

## 방법

1. 세포마다 발현량이 높은 순서로 유전자 이름을 나열해 "세포 문장"을 만듭니다 (기본 200개).
2. 모델 카드에 나온 세포 종류 예측 프롬프트에 그대로 넣습니다.
3. 모델의 답은 자유로운 글("Kupffer cell", "hepatic stellate cell" 등)이라, 키워드 규칙으로 위 표의 6개 분류에 맞춥니다 ([labels.py](src/c2s_biliary/labels.py)).
4. 정확도, macro F1, 분류별 정밀도·재현율, 혼동 행렬을 계산합니다.

## 실행 방법

```bash
git clone https://github.com/HanJaemin-kr/c2s-biliary-bench.git
cd c2s-biliary-bench
python -m venv .venv
.venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

데이터 받기 (약 50MB):

```bash
python scripts/01_download.py
```

모델 실행에는 GPU가 필요합니다. 먼저 자신의 GPU에 맞는 CUDA 버전의 PyTorch를 [공식 안내](https://pytorch.org/get-started/locally/)대로 설치한 뒤 나머지를 설치합니다.

```bash
pip install -e ".[model]"

# 2B 모델, 담도암 세포를 종류마다 200개씩 (빠른 확인용)
python scripts/02_predict.py

# 27B 모델을 4비트로, 담도암과 간세포암의 모든 세포
python scripts/02_predict.py --model vandijklab/C2S-Scale-Gemma-2-27B --quantization 4bit --cancer-type all --max-cells-per-type 0 --out results/predictions_27b.csv

python scripts/03_evaluate.py --predictions results/predictions_27b.csv
```

Linux에서는 `bash scripts/run_quick.sh` 한 줄로 받기·실행·채점을 이어서 합니다. 이 스크립트는 모델 파일을 공용 캐시가 아니라 프로젝트 안 `data/hf`에 받습니다.

중간에 멈추면 같은 명령으로 다시 실행하세요. 끝난 세포는 건너뜁니다.

| 모델 | 필요한 GPU 메모리 (대략) |
|---|---|
| 2B, 원본 | 6GB 이상 |
| 27B, 4비트 | 20GB 이상 |
| 27B, 원본 | 54GB 이상 |

## 알아둘 한계

- **라벨 맞추기가 거칩니다.** 모델 답을 6개 분류로 묶는 키워드 규칙은 2B 첫 실행의 답을 보고 한 번 고친 것입니다. 다른 모델이나 데이터에서는 `*_raw_answers.csv`를 읽고 다시 확인해야 합니다.
- **악성 세포와 정상 상피세포를 구분하지 않습니다.** 둘 다 `epithelial/malignant`로 묶습니다. 모델이 "hepatocyte"라고 답해도 맞은 것으로 칩니다.
- **정답도 완벽하지 않습니다.** 저자 라벨은 클러스터 단위로 붙인 것이고, NK 세포처럼 표에 없는 종류는 가까운 분류에 들어가 있습니다.
- **데이터셋이 하나입니다.** 10x Genomics 한 가지 방식, 환자 10명의 간내 담도암입니다. 담낭암과 간외 담도암은 들어 있지 않습니다.
- **학습 데이터와 겹칠 수 있습니다.** 이 데이터가 모델 학습에 쓰였는지는 확인하지 못했습니다.

## 앞으로 할 일

- [x] 2B 모델로 첫 결과 내고 라벨 규칙 다듬기
- [ ] 27B(4비트) 결과와 비교. 담도암 종양세포를 "cholangiocyte"로 더 잘 알아보는지 확인
- [ ] 세포 문장 길이(100 / 200 / 500 / 1000개)에 따른 정확도 변화
- [ ] 다른 담도암 데이터셋 추가 (예: GSE138709)
- [ ] 담낭암 추가. 후보는 [GSE201425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE201425) (담도계암 환자 5명 중 담낭암 2명, 면역세포 위주). 세포별 라벨 파일의 위치와 출처를 먼저 확인해야 함
- [ ] 담도암 데이터로 LoRA 미세조정 후 다시 측정

## 라이선스와 출처

- 이 저장소의 코드: MIT
- 모델: van Dijk Lab(Yale), Google Research, Google DeepMind. 2B 가중치는 CC-BY-4.0이며, 다른 크기는 각 모델 카드를 확인하세요. 논문: Rizvi 외, [Scaling Large Language Models for Next-Generation Single-Cell Analysis](https://www.biorxiv.org/content/10.1101/2025.04.14.648850v1)
- 데이터: Ma 외, *Tumor Cell Biodiversity Drives Microenvironmental Reprogramming in Liver Cancer*, Cancer Cell 2019 (GSE125449). 데이터 파일은 이 저장소에 넣지 않고 GEO에서 직접 받습니다.
