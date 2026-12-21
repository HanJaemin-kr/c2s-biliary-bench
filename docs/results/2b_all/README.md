# GSE125449 · C2S-Scale 2B

| Group | Cells | Accuracy | Macro F1 | Strict accuracy | Strict macro F1 |
|---|---:|---:|---:|---:|---:|
| iCCA | 5,931 | 0.951 | 0.949 | 0.766 | 0.892 |
| HCC | 3,821 | 0.951 | 0.952 | 0.921 | 0.943 |

These are the aggregate results reported in the [original 2B commit](https://github.com/HanJaemin-kr/c2s-biliary-bench/commit/bbcbdb80ee4bfabababa4b2ae19cc6831395ba58). The per-cell predictions of that run are in this folder as [2b_all.csv](2b_all.csv) (they were missing at first because of a wrong ignore rule). Model revision: `5ddf28b8f1c81b7ab7a9be192924da82b6c5d512` of `vandijklab/C2S-Scale-Gemma-2-2B`. The scoring groups are coarse cell categories. The strict setting still scores within those same broad categories.

원본 커밋에 보고된 집계 결과입니다. 그 실행의 세포별 답변은 이 폴더의 [2b_all.csv](2b_all.csv)에 있습니다(처음에는 무시 규칙 실수로 빠져 있었습니다). 모델 리비전은 위와 같습니다. 파일 형식과 다른 실행(2B 4비트, 27B 4비트)은 [결과 파일 설명](../README.md)에 있습니다. 같은 설정의 새 실행으로 결과를 비교할 수 있습니다.

## 다시 실행하기 / Rerun

From the repository root, after [installing the model dependencies](../../../README.md#실행-방법), use a fresh output path for this model and configuration.

```bash
python scripts/01_download.py
python scripts/02_predict.py --model vandijklab/C2S-Scale-Gemma-2-2B --quantization none --cancer-type all --n-genes 200 --max-cells-per-type 0 --out results/predictions_2b_all.csv
python scripts/03_evaluate.py --predictions results/predictions_2b_all.csv
```

The inference script writes per-cell predictions. The evaluation prints strict and lenient aggregate scores, saves the lenient per-class scores and confusion matrices per cancer type, and saves an answer summary. Record the repository commit, model revision, dependency versions, and settings when sharing the run.

[재현 결과나 차이 공유 / Share a rerun or discrepancy](https://github.com/HanJaemin-kr/c2s-biliary-bench/issues/new?template=reproduction.yml)
