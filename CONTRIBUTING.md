# 기여하기 / Contributing

담도암·담낭암 연구에 쓸 수 있는 공개 데이터 출처, 메타데이터 수정, 분석 재현 결과를 받습니다. 한국어와 영어 모두 환영합니다.

We welcome public dataset references, metadata corrections, and reproducible analyses for biliary tract cancers. Korean and English are both welcome.

| 기여 / Contribution | 처음에 필요한 것 / What to submit |
|---|---|
| 데이터 추가·정정 / Dataset or correction | [제보 양식 / Dataset form](https://github.com/HanJaemin-kr/c2s-biliary-bench/issues/new?template=dataset.yml)에 GEO 등 공개 링크와 발견한 내용 한 줄 / A public link plus one sentence |
| 라벨 검토 / Label review | 같은 양식에 데이터 ID, 원문 라벨, 제안한 용어 ID와 근거 링크 / Accession, source label, proposed term ID, evidence link |
| 분석 재현 / Reproduction | [재현 양식 / Reproduction form](https://github.com/HanJaemin-kr/c2s-biliary-bench/issues/new?template=reproduction.yml)에 비교한 데이터와 실행 방법 또는 결과 링크 / Dataset plus commands or a public result link |

## 반영 기준 / Review criteria

1. 원본 연구와 저장소 링크를 확인하고, 표에 있는 암종·환자·샘플 수의 근거를 대조합니다. / Check the primary study and archive for disease types and cohort counts.
2. 세포별 라벨의 파일 위치가 확인되면 파일명과 출처를 기록합니다. 라벨을 매핑할 때는 원문과 근거를 보존합니다. / Record the annotation filename and source when verified. Preserve source labels and evidence for mappings.
3. 합의된 수정이나 재현 결과는 관련 이슈·PR 링크와 함께 반영합니다. 직접 PR을 열 경우 [카탈로그](catalog/README.md)의 표와 CSV를 함께 갱신해 주세요. / Link the issue or PR when integrating reviewed contributions. If submitting a PR, update the human-readable catalog and its CSV together.

공개 데이터 메타데이터와 공개 연구 결과만 제출해 주세요. 진료기록, 환자 식별정보, 비공개 환자별 파일은 공개 이슈나 PR에 올리지 마세요. 접근 제한 자료는 공개 설명이나 원본 저장소의 신청 페이지를 링크해 주세요.

Submit only public dataset metadata or research outputs that can be shared publicly. Exclude medical records, identifiers, and private patient-level files. For controlled-access studies, link the public record or original access page.
