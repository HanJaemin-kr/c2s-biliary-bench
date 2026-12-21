# 담도암·담낭암 공개 단일세포 연구 노트

마지막 정리일 2026-12-21

공개 단일세포 데이터를 찾고, 논문 저자의 세포 라벨과 분석 조건을 확인하고, 다른 연구자가 같은 분석을 다시 실행할 수 있게 만드는 프로젝트다. 신약 표적과 진단 바이오마커 연구에 활용할 때는 **어떤 검체에서 관찰한 결과인지, 다른 환자군에서도 재현됐는지, 후속 검증이 어디까지 진행됐는지**를 따라갈 수 있도록 기록한다.

| 지금 확인하고 싶은 것 | 열어볼 곳 |
|---|---|
| 프로젝트에 들어 있는 데이터와 라벨 | [공개 카탈로그](../catalog/README.md) · [원문 라벨 매핑](../catalog/cell-labels.csv) |
| 첫 모델 실행에서 무엇을 봤는지 | [2B 집계 결과와 재실행 명령](results/2b_all/README.md) |
| 조사한 내용을 실제 작업으로 어떻게 옮기는지 | [이슈 #1 · 두 코호트와 재사용 논문 추가](https://github.com/HanJaemin-kr/c2s-biliary-bench/issues/1) |
| 새로운 근거나 오류를 어떻게 보태는지 | [기여 방법](../CONTRIBUTING.md) |

## 1. 공개 데이터와 재사용 논문

| 데이터 | 연구 구성 | 저장소 상태 및 확인할 항목 | 출처 |
|---|---|---|---|
| **GSE125449** | 간내 담도암(iCCA) 환자 10명, 간세포암(HCC) 비교군 9명 | 카탈로그 등록, 저자 라벨과 로더 확인. 2B·2B 4비트·27B 4비트의 집계와 세포별 예측 공개([결과 폴더](results/README.md)). | [GEO](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE125449) · [Ma 외](https://doi.org/10.1016/j.ccell.2019.08.007) |
| **GSE138709** | 간내 담도암 종양 검체 5개, 인접 비종양 검체 3개 | 카탈로그 등록. 발현 자료와 연결할 저자 세포별 라벨 파일 위치 확인 필요. 검체 수는 환자 수와 구분. | [GEO](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE138709) · [Zhang 외](https://doi.org/10.1016/j.jhep.2020.05.039) |
| **GSE201425** | 간내 담도암 2명, 담낭암 2명, 원위부 담도암 1명, 총 16개 검체. 진행성 담도계암 면역 미세환경 연구 | 로더와 결과 추가(2026-12-21). GEO에 세포별 저자 라벨 없음, 마커 기반 기준 라벨 사용. 담낭암 환자 2명의 관찰은 후속 연구에서 확인할 단서로 해석. | [GEO](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE201425) |
| **HRA009841** | 담낭암 환자 102명 규모의 단일세포 아틀라스 | 이슈 #1 추가 후보. GSA는 공개 접근으로 표시. 처리된 발현 행렬과 저자 세포별 라벨의 파일명·위치·이용 조건 확인 필요. | [GSA](https://ngdc.cncb.ac.cn/gsa-human/browse/HRA009841) · [원본 논문](https://doi.org/10.1038/s41588-025-02236-9) |
| **HRA010272** | 담도암 검체 21개와 만성 담도 염증 검체 7개 | 이슈 #1 추가 후보. 논문은 원시 FASTQ의 GSA 등록과 기타 자료의 저자 요청 경로를 안내. 실제 원시 파일 접근 조건과 처리 데이터 제공 여부 확인 필요. | [원본 논문](https://doi.org/10.1186/s13045-025-01716-z) |

**재사용이 확인된 사례.** GSE125449와 GSE138709를 함께 이용해 간내 담도암 악성세포의 줄기세포 유사성과 면역 특성을 분석한 연구가 있다. 카탈로그에 이 논문을 연결할 때는 원본 연구와 재사용 논문을 따로 표시하고, 실제로 다룬 질문을 한 줄로 적는다. [재사용 논문](https://pmc.ncbi.nlm.nih.gov/articles/PMC9076354/)

**메타데이터 기록 원칙.** 암종, 채취 조직, 세포 유형, 악성 여부를 각각 기록한다. 원문 라벨을 보존하고 표준 용어 ID는 근거가 확인될 때 연결한다. 파일 접근은 원시 시퀀싱·처리 발현 행렬·저자 라벨 각각에 대해 공개 다운로드, 승인 또는 요청, 미확인 상태를 기록한다. [CELLxGENE 메타데이터 안내](https://cellxgene.cziscience.com/docs/032__Contribute%20and%20Publish%20Data)

## 2. 첫 벤치마크 결과를 읽는 법

GSE125449의 저자 라벨이 있는 9,752개 세포를 대상으로 C2S-Scale 2B에 세포 유형을 물었다. 세포마다 발현량 순으로 최대 200개 유전자 이름을 넣었고, 논문 저자 라벨과 모델 응답을 6개 범주로 묶어 비교했다. [평가 코드](../scripts/03_evaluate.py) · [보고된 집계](results/2b_all/README.md)

| 암종 | 평가 세포 | 기본 정확도 | 엄격 정확도 |
|---|---:|---:|---:|
| 간내 담도암 | 5,931 | 95.1% | 76.6% |
| 간세포암 | 3,821 | 95.1% | 92.1% |

- **같은 점수의 의미를 코드에서 확인한다.** 저자가 `Malignant cell`로 분류한 세포에 모델이 `cholangiocyte`, `hepatocyte`, `enterocyte` 중 어느 것으로 답하든 지금의 엄격 채점에서는 같은 상피·악성 범주로 처리된다. `progenitor cell`처럼 일부 계통이 불명확한 표현은 엄격 모드에서 제외한다. 95.1%는 6개 범주 일치율이다. [채점 규칙](../src/c2s_biliary/labels.py)
- **오류를 보려면 원문 답변을 함께 본다.** 보고된 간내 담도암 `Malignant cell` 1,178개 중 약 38%가 `progenitor cell`, 16%가 `enterocyte`, 5%가 `cholangiocyte` 응답을 받았다. 재실행 결과를 공유할 때 원문 라벨, 모델 응답, 매핑된 범주, 연구용 검체 ID를 함께 기록하면 집계 뒤의 오류를 추적할 수 있다. [최초 결과 커밋](https://github.com/HanJaemin-kr/c2s-biliary-bench/commit/bbcbdb80ee4bfabababa4b2ae19cc6831395ba58)
- **환자별 반복성을 확인한다.** 진동 데이터에서 설비 19대의 파형을 수천 개로 나눠도 설비 수는 19대다. 마찬가지로 같은 환자의 세포가 많을수록 환자 수가 늘어나는 것은 아니다. 결과를 비교할 때 환자별 분포와 독립 코호트에서의 반복 여부가 필요하다. 첫 실행 뒤 채점 규칙을 수정했고 모델 학습 데이터와의 중복 여부도 미확인이다. [단일세포 분석의 생물학적 반복 연구](https://pmc.ncbi.nlm.nih.gov/articles/PMC8479118/) · [프로젝트 한계](../README.md#알아둘-한계)

## 3. 신약·진단 연구에서 어떤 근거가 더 필요한가

| 연구 질문 | 지금 공개 데이터로 할 수 있는 것 | 후속 검증 |
|---|---|---|
| **어떤 신약 표적을 먼저 살펴볼까?** | 후보 발현이 어느 암종·세포 유형에서 관찰되는지, 얼마나 많은 환자에서 반복되는지 비교 | 단백질 수준, 정상조직 발현, 기능적 효과를 독립 자료와 실험에서 확인 |
| **어떤 환자군에서 치료 반응을 연구할까?** | 표적별로 암종, 검사 종류, 확인 가능한 자료를 연결 | 검증된 검사 결과와 실제 치료·반응 자료가 연결된 환자 코호트 |
| **담도 협착에서 새 표지자가 진단에 도움 될까?** | 종양과 염증·비종양 검체에서 차이가 반복되는 후보를 정리 | 실제 진단이 어려운 환자군에서 기존 검사와 비교하고 후속 검증 |

**HER2는 근거 카드의 예시다.** 단일세포 `ERBB2` RNA 발현, 단백질 IHC, 유전자 증폭, 치료 반응은 서로 다른 근거다. FDA의 자니다타맙 승인 사례는 승인된 검사에서 HER2 IHC 3+가 확인된 특정 진행성 담도계암 환자군을 대상으로 한다. 퓨티바티닙 사례는 간내 담도암의 FGFR2 융합 또는 재배열을 기준으로 한다. 카탈로그에 근거를 쌓을 때는 검사와 임상적 의미를 각각 붙인다. [FDA 자니다타맙 승인](https://www.fda.gov/drugs/cancer-approvals/fda-grants-accelerated-approval-zanidatamab-hrii-previously-treated-unresectable-or-metastatic-her2) · [FDA 퓨티바티닙 승인 정보](https://www.accessdata.fda.gov/scripts/opdlisting/oopd/detailedIndex.cfm?cfgridkey=635018)

**진단 검증의 실제 사례.** Bilemut 연구는 담도 협착이 의심된 68명의 전향적 코호트에서 담즙 유리 DNA 분석을 초기 병리 결과와 비교했다. 단일세포 조직 자료에서 후보를 발견하는 단계와 실제 검사 대상 환자에서 성능을 측정하는 단계의 차이를 공부하기 좋은 사례다. [Bilemut 연구](https://pubmed.ncbi.nlm.nih.gov/34285068/) · [EDRN 검증 단계](https://edrn.cancer.gov/about-edrn/five-phase-approach-and-prospective-specimen-collection-retrospective-blinded-evaluation-study-design/)

## 4. 비교해본 프로젝트

| 프로젝트 | 실제로 제공하는 것 | 참고할 방식 |
|---|---|---|
| [scAtlasLC](https://scatlaslc.ccr.cancer.gov/) · [TISCH2](https://tisch.compbio.cn/gallery/?cancer=LIHC&species=) | 간암 또는 여러 암종의 단일세포 탐색. TISCH2에 GSE125449 일부 수록 | 기존 뷰어를 연결하고 환자·검체 범위와 라벨 차이를 명시 |
| [scEval](https://github.com/HelloWorldLTY/scEval) | 여러 단일세포 모델을 공통 과제로 비교하고 모델 출력도 채점 | 동일한 평가 세포와 기준으로 외부 결과를 받는 방식 |
| [Open Targets](https://platform-docs.opentargets.org/evidence) · [CIViC](https://docs.civicdb.org/en/latest/curating/evidence.html) | 표적과 질병의 근거를 연결. CIViC는 공개 근거 제보와 검토를 운영 | 암종·후보·검체·측정 방식·출처를 단위로 기록하고 한 건씩 검토 |
| [미국 NCI EDRN](https://edrn.cancer.gov/about-edrn/five-phase-approach-and-prospective-specimen-collection-retrospective-blinded-evaluation-study-design/) | 발견부터 검증·전향적 검진 평가까지 단계화 | 의도한 검사 대상, 비교군, 기존 검사, 검증 단계를 함께 표시 |
| [국립암센터 담도암 라이브러리](https://www.data.go.kr/data/15091792/fileData.do) · [Precision-BTC Registry](https://precision-btc.eu/assets/site/upload/files/dissemination/INT-BTC%20Registry_Presentation.pdf) | 국내 진단 메타데이터와 국제 다기관 임상등록 자료 | 공개 목록에 제공 항목과 공식 접근 신청 경로를 연결 |

## 5. 다시 공부할 때 · 20분 실습

1. **5분.** GSE125449 GEO 페이지에서 환자 수, 검체 수, 보충 파일 목록을 찾는다. `matrix.mtx.gz`는 발현 행렬, `genes.tsv.gz`는 유전자 목록, `barcodes.tsv.gz`는 세포 ID, `samples.txt.gz`는 검체 정보와 저자 라벨이다. [GEO](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE125449) · [로더](../src/c2s_biliary/geo.py)
2. **10분.** 저자가 `Malignant cell`로 적은 세포에 모델이 `enterocyte`로 답하면 왜 엄격 채점에서 점수를 얻는지 `_RULES`와 `_NO_LINEAGE`를 보고 설명해 본다. 확인할 답은 “두 라벨이 같은 넓은 범주로 매핑되며, `enterocyte`는 엄격 제외 조건에 해당하지 않는다”이다. [라벨 코드](../src/c2s_biliary/labels.py)
3. **5분.** HRA009841에서 내려받을 수 있는 파일 하나를 찾거나, 연구자가 원시 자료·처리 행렬·라벨 중 어디까지 바로 접근할 수 있는지 적어 본다. 모르는 칸은 미확인으로 기록한다. [GSA](https://ngdc.cncb.ac.cn/gsa-human/browse/HRA009841) · [이슈 #1](https://github.com/HanJaemin-kr/c2s-biliary-bench/issues/1)

## 조사 업데이트 양식

새 논문이나 파일을 확인했을 때 한 건씩 아래 형식으로 적는다. 환자 기록, 개인 식별정보, 비공개 파일은 공개 저장소에 넣지 않는다.

| 확인일 | 데이터 ID 또는 논문 | 확인한 사실과 출처 링크 | 미확인 항목·다음 확인 | 이슈·결과 링크 |
|---|---|---|---|---|
| 2026-12-21 | HRA009841 · HRA010272 | 두 연구의 아카이브·논문 링크를 조사해 추가 작업을 등록했다. | 처리 행렬과 세포 라벨 위치 및 접근 조건 | [이슈 #1](https://github.com/HanJaemin-kr/c2s-biliary-bench/issues/1) |
| 2026-12-21 | GSE125449 · C2S-Scale 27B(4비트), 2B(4비트) | 같은 9,752개 세포로 두 실행을 추가했다. 27B는 간내 담도암 `Malignant cell`의 28%를 `cholangiocyte`로 답했고(2B는 5%), 내피세포의 37%를 `basal cell`로 답해 6개 범주 정확도는 2B보다 낮았다(간내 담도암 85.7%). 2B는 4비트로 압축해도 점수가 같았다. 최초 2B 실행의 세포별 예측과 모델 리비전도 저장소에 올렸다. | 27B를 원본 정밀도로 돌렸을 때의 결과(GPU 메모리 54GB 초과 필요). 환자별 분포 | [결과 폴더](results/README.md) · [README 결과](../README.md#결과-2026-12-21) |
| 2026-12-21 | GSE201425 · C2S-Scale 2B, 27B(4비트) | GEO에 세포별 저자 라벨이 없어 군집과 마커 유전자로 기준 라벨을 만들었다(76,604개). 2B 정확도는 담낭암 0.964, 원위부 담도암 0.975, 간내 담도암 0.919. 두 모델 모두 상피세포를 담낭·담도 세포로 답한 비율이 1% 미만이었다. [분석](results/gse201425.md) | 기준 라벨을 논문 저자 주석과 대조. 복막 전이 검체의 중피세포 구분 | [결과 폴더](results/gse201425_2b_all/) |
