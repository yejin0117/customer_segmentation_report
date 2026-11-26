# 이커머스 고객 세분화 & 맞춤형 프로모션 제안

이커머스 고객 400명의 RFM 데이터를 KMeans로 군집화하고, 군집 요약표에 대한 AI의 해석을 원본 데이터와 비교해 검증한 미니 프로젝트입니다.

- 결과 웹사이트: `index.html`
- 결과 보고서: `report/고객세분화_결과보고서.docx`

## 주요 결과

| 군집 | 이름 | 고객 비중 | 평균 지출액(만원) | 평균 구매빈도(회) | 평균 최근구매경과일(일) |
|---|---|---|---|---|---|
| C0 | VIP 단골형 | 19.2% | 187.0 | 29.9 | 10.1 |
| C1 | 꾸준한 일반형 | 31.0% | 77.5 | 13.3 | 36.4 |
| C2 | 휴면 위험형 | 24.8% | 66.9 | 9.8 | 207.6 |
| C3 | 가벼운 구매형 | 25.0% | 15.6 | 2.2 | 20.7 |

- K=4 선택: 엘보우, 실루엣 점수(0.588, 최고), Davies-Bouldin 지수(0.547, 최저)가 모두 K=4를 가리킴
- VIP 군집(고객의 19.2%)이 총지출의 44.7%를 차지
- AI 주장 10개 검증 결과: 근거 있음 3, 일부 근거 2, 근거 없음 4, 검증 불가 1

## 분석 과정

1. 결측치 처리: R·F·M 결측 3건을 중앙값으로 대체
2. 변수 선택: R·F·M만 군집화에 사용 (연령·채널은 AI 해석 검증용)
3. 표준화: StandardScaler
4. K 결정: K=2~10의 엘보우·실루엣 점수 비교
5. KMeans(K=4) 군집화 및 요약표 생성
6. AI 소크라테스식 검증: 요약표만 전달해 받은 페르소나·마케팅 해석을 원본 분포와 대조

## 폴더 구성

```
├── index.html                      # 결과 웹사이트
├── analysis/kmeans_rfm_analysis.py # 전처리·군집화 코드
├── data/
│   ├── ecommerce_customers.csv     # 원본 데이터
│   ├── customers_with_cluster.csv  # 고객별 군집 라벨
│   ├── cluster_summary.csv         # 군집 요약표
│   └── k_table.csv                 # K별 지표
├── images/                         # 그래프
└── report/                         # Word 보고서
```

## 실행 방법

```bash
pip install pandas scikit-learn matplotlib
python analysis/kmeans_rfm_analysis.py data/ecommerce_customers.csv
```

실행한 폴더에 군집 결과 CSV와 그래프 이미지가 생성됩니다.

---
안양대학교 소프트웨어학과 송예진
