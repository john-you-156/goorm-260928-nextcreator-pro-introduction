# =====================================================================
#  빅데이터분석기사 실기 [작업형 1유형] 최종 따라치기
#  - 사용법: 먼저 `python make_data.py` 실행 → data/ 폴더 생성
#           문제를 읽고, 아래 코드를 "직접 타이핑"하며 실행해 볼 것
#  - 실제 시험 환경: print()로만 출력됨 (df만 쓰면 안 보임!)
#                   답은 정수/소수 등 문제에서 요구한 형태로 print
# =====================================================================
import pandas as pd
import numpy as np

# ---------------------------------------------------------------------
# [0] 시험장 생존 명령어 (막히면 이걸로 찾는다)
# ---------------------------------------------------------------------
# print(dir(pd))                     # pandas 함수 목록
# print(help(pd.DataFrame.fillna))   # 함수 사용법
# import sklearn.preprocessing; print(dir(sklearn.preprocessing))

# ---------------------------------------------------------------------
# [1] 데이터 확인 기본 루틴 (시험 시작하면 무조건 이것부터)
# ---------------------------------------------------------------------
df = pd.read_csv("data/members.csv")
print(df.head())
print(df.shape)
print(df.info())
print(df.isnull().sum())
print(df.describe())


# =====================================================================
#  PART 1. 결측치
# =====================================================================

# ---------------------------------------------------------------------
# 문제 1. 결측치가 가장 많은 컬럼명을 출력하시오.
# ---------------------------------------------------------------------
df = pd.read_csv("data/members.csv")
result = df.isnull().sum().sort_values(ascending=False).index[0]
print(result)
# 같은 답: df.isnull().sum().idxmax()

# ---------------------------------------------------------------------
# 문제 2. 결측치 비율이 50% 이상인 컬럼은 삭제하고,
#         'f1' 컬럼의 결측치는 city별 f1 중앙값으로 대체한 뒤
#         f1의 평균을 소수점 둘째 자리까지 출력하시오.
# ---------------------------------------------------------------------
df = pd.read_csv("data/members.csv")
ratio = df.isnull().sum() / len(df)
print(ratio)
drop_cols = ratio[ratio >= 0.5].index
df = df.drop(columns=drop_cols)

df["f1"] = df["f1"].fillna(df.groupby("city")["f1"].transform("median"))
print(round(df["f1"].mean(), 2))

# ---------------------------------------------------------------------
# 문제 3. [기출 2회형] 데이터의 앞에서부터 70%만 사용하여
#         f1의 결측치를 f1 중앙값으로 대체하고,
#         대체 전/후 f1 표준편차의 차이(절대값)를 소수점 둘째 자리까지 출력
# ---------------------------------------------------------------------
df = pd.read_csv("data/members.csv")
df = df.iloc[: int(len(df) * 0.7)]          # 앞 70% (행 개수 int 처리 주의)
before = df["f1"].std()
df["f1"] = df["f1"].fillna(df["f1"].median())
after = df["f1"].std()
print(round(abs(before - after), 2))

# ---------------------------------------------------------------------
# 문제 4. 결측치가 하나라도 있는 행을 제거한 후 남은 행의 수를 출력하시오.
#         또, f3의 결측치는 최빈값으로 채운 뒤 'gold' 개수를 출력하시오.
# ---------------------------------------------------------------------
df = pd.read_csv("data/members.csv")
print(len(df.dropna()))

df["f3"] = df["f3"].fillna(df["f3"].mode()[0])   # mode()는 Series → [0]
print((df["f3"] == "gold").sum())


# =====================================================================
#  PART 2. 이상치 (IQR / 표준편차 / 조건)
# =====================================================================

# ---------------------------------------------------------------------
# 문제 5. [기출 2회형] f5 컬럼의 1사분위수와 3사분위수의 차이를
#         절대값으로 구하고 정수로 출력하시오.
# ---------------------------------------------------------------------
df = pd.read_csv("data/members.csv")
q1 = df["f5"].quantile(0.25)
q3 = df["f5"].quantile(0.75)
print(int(abs(q3 - q1)))

# ---------------------------------------------------------------------
# 문제 6. IQR 방식으로 qsec 컬럼의 이상치를 찾고, 이상치의 개수를 출력.
#         (Q1 - 1.5*IQR 미만, Q3 + 1.5*IQR 초과)
# ---------------------------------------------------------------------
df = pd.read_csv("data/cars.csv")
q1 = df["qsec"].quantile(0.25)
q3 = df["qsec"].quantile(0.75)
iqr = q3 - q1
lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr
outlier = df[(df["qsec"] < lower) | (df["qsec"] > upper)]
print(len(outlier))

# ---------------------------------------------------------------------
# 문제 7. 평균으로부터 1.5 표준편차를 벗어나는 mpg 값들의 합을 출력.
# ---------------------------------------------------------------------
df = pd.read_csv("data/cars.csv")
m = df["mpg"].mean()
s = df["mpg"].std()
cond = (df["mpg"] < m - 1.5 * s) | (df["mpg"] > m + 1.5 * s)
print(round(df.loc[cond, "mpg"].sum(), 2))

# ---------------------------------------------------------------------
# 문제 8. age 컬럼에서 음수이거나 소수점이 있는 값(이상값)을 제거하고,
#         남은 나이의 평균을 정수(버림)로 출력. (결측치 행도 제외)
# ---------------------------------------------------------------------
df = pd.read_csv("data/members.csv")
df = df[df["age"] >= 0]                     # NaN은 비교 결과 False → 같이 빠짐
df = df[df["age"] == np.floor(df["age"])]   # 소수점 있는 값 제거
print(int(df["age"].mean()))


# =====================================================================
#  PART 3. 정렬 / 상위 N / 값 대체
# =====================================================================

# ---------------------------------------------------------------------
# 문제 9. [기출 1회형] views 기준 내림차순 정렬 후, 상위 10개의 views 값을
#         10번째 값으로 대체한다. 그 후 age가 50 이상인 데이터의
#         views 평균을 소수점 둘째 자리까지 출력하시오.
# ---------------------------------------------------------------------
df = pd.read_csv("data/members.csv")
df = df.sort_values("views", ascending=False).reset_index(drop=True)
tenth = df.loc[9, "views"]
df.loc[:9, "views"] = tenth                 # loc 슬라이싱은 끝(9) 포함!
print(round(df[df["age"] >= 50]["views"].mean(), 2))

# ---------------------------------------------------------------------
# 문제 10. f5 상위 5% 이상인 데이터의 f1 평균 (결측 제외)을 소수 셋째 자리까지
# ---------------------------------------------------------------------
df = pd.read_csv("data/members.csv")
cut = df["f5"].quantile(0.95)
print(round(df[df["f5"] >= cut]["f1"].mean(), 3))

# ---------------------------------------------------------------------
# 문제 11. nlargest / nsmallest : hp 상위 3개 차량의 mpg 합
# ---------------------------------------------------------------------
df = pd.read_csv("data/cars.csv")
print(df.nlargest(3, "hp")["mpg"].sum())
print(df.nsmallest(3, "hp")[["model", "hp"]])


# =====================================================================
#  PART 4. 스케일링 (Min-Max / 표준화)
# =====================================================================

# ---------------------------------------------------------------------
# 문제 12. [기출 1회형] qsec 컬럼을 Min-Max 스케일링 후
#          0.5보다 큰 값의 개수를 출력하시오.
# ---------------------------------------------------------------------
df = pd.read_csv("data/cars.csv")
# 방법 1) 공식
df["qsec_mm"] = (df["qsec"] - df["qsec"].min()) / (df["qsec"].max() - df["qsec"].min())
print((df["qsec_mm"] > 0.5).sum())

# 방법 2) sklearn  (fit_transform에는 2차원 [[ ]] 로 넣는다)
from sklearn.preprocessing import MinMaxScaler
scaler = MinMaxScaler()
df["qsec_mm2"] = scaler.fit_transform(df[["qsec"]])
print(len(df[df["qsec_mm2"] > 0.5]))

# ---------------------------------------------------------------------
# 문제 13. f5를 표준화(Z-score)한 후 최댓값과 최솟값의 차이를 소수 셋째 자리까지
#   주의: pandas std()는 ddof=1, StandardScaler는 ddof=0 → 값 다를 수 있음
# ---------------------------------------------------------------------
df = pd.read_csv("data/members.csv")
z = (df["f5"] - df["f5"].mean()) / df["f5"].std()
print(round(z.max() - z.min(), 3))

from sklearn.preprocessing import StandardScaler
z2 = StandardScaler().fit_transform(df[["f5"]])
print(round(z2.max() - z2.min(), 3))


# =====================================================================
#  PART 5. 그룹별 집계 (groupby / pivot / crosstab)
# =====================================================================

# ---------------------------------------------------------------------
# 문제 14. city, f4 별 f5 평균을 구하고, 평균이 가장 높은 (city, f4) 조합의
#          f5 평균값을 소수 둘째 자리까지 출력
# ---------------------------------------------------------------------
df = pd.read_csv("data/members.csv")
g = df.groupby(["city", "f4"])["f5"].mean().sort_values(ascending=False)
print(g.index[0], round(g.iloc[0], 2))

# ---------------------------------------------------------------------
# 문제 15. 남성(M) 중 f2 == 0 인 사람들 중에서 city별 인원수가
#          가장 많은 city를 출력
# ---------------------------------------------------------------------
df = pd.read_csv("data/members.csv")
cond = (df["gender"] == "M") & (df["f2"] == 0)
print(df[cond]["city"].value_counts().index[0])

# ---------------------------------------------------------------------
# 문제 16. 성별 비율 / 비율 계산 : gender가 F인 비율 (소수 셋째 자리)
# ---------------------------------------------------------------------
df = pd.read_csv("data/members.csv")
print(round(df["gender"].value_counts(normalize=True)["F"], 3))

# ---------------------------------------------------------------------
# 문제 17. city별 f5 평균 중 최댓값과 최솟값의 차이 (pivot_table / agg)
# ---------------------------------------------------------------------
df = pd.read_csv("data/members.csv")
pv = df.pivot_table(index="city", values="f5", aggfunc="mean")
print(round(pv["f5"].max() - pv["f5"].min(), 2))

agg = df.groupby("city")["f5"].agg(["mean", "std", "count"])
print(agg)

# ---------------------------------------------------------------------
# 문제 18. crosstab : city x gender 교차표에서 서울의 F 인원 수
# ---------------------------------------------------------------------
df = pd.read_csv("data/members.csv")
ct = pd.crosstab(df["city"], df["gender"])
print(ct)
print(ct.loc["서울", "F"])


# =====================================================================
#  PART 6. 날짜/시간 (datetime) — 매회 거의 출제
# =====================================================================

# ---------------------------------------------------------------------
# 문제 19. sales 데이터에서 2022년 월별 총 매출(Price*Qty)이 가장 큰 월과
#          그 매출액을 출력하시오.
# ---------------------------------------------------------------------
df = pd.read_csv("data/sales.csv")
df["Date"] = pd.to_datetime(df["Date"])
df["year"] = df["Date"].dt.year
df["month"] = df["Date"].dt.month
df["day"] = df["Date"].dt.day
df["dayofweek"] = df["Date"].dt.dayofweek   # 월=0 ... 일=6
df["sales"] = df["Price"] * df["Qty"]

g = df[df["year"] == 2022].groupby("month")["sales"].sum()
print(g.idxmax(), g.max())

# ---------------------------------------------------------------------
# 문제 20. 주말(토,일)과 평일의 일평균 매출 차이(절대값)를 정수로 출력.
#          (일평균: 날짜별 합계를 먼저 구한 뒤 평균)
# ---------------------------------------------------------------------
daily = df.groupby(["Date", "dayofweek"])["sales"].sum().reset_index()
weekend = daily[daily["dayofweek"] >= 5]["sales"].mean()
weekday = daily[daily["dayofweek"] < 5]["sales"].mean()
print(int(abs(weekend - weekday)))

# ---------------------------------------------------------------------
# 문제 21. Event가 1이면 판매가를 80%로 계산할 때,
#          2023년 매장(Store)별 총 매출이 가장 큰 매장과 금액
# ---------------------------------------------------------------------
df["price2"] = np.where(df["Event"] == 1, df["Price"] * 0.8, df["Price"])
df["sales2"] = df["price2"] * df["Qty"]
g = df[df["year"] == 2023].groupby("Store")["sales2"].sum()
print(g.idxmax(), int(g.max()))

# ---------------------------------------------------------------------
# 문제 22. resample / 기간 필터 : 2023-03-01 ~ 2023-05-31 사이 A매장 총 판매량
# ---------------------------------------------------------------------
cond = (df["Date"] >= "2023-03-01") & (df["Date"] <= "2023-05-31") & (df["Store"] == "A")
print(df[cond]["Qty"].sum())

m = df.groupby(df["Date"].dt.to_period("M"))["sales"].sum()  # 연-월별 합계 (버전 무관)
print(m.head())
# 시험장 구버전 pandas에선 df.set_index("Date").resample("M")["sales"].sum() 도 가능

# ---------------------------------------------------------------------
# 문제 23. 날짜 차이 : members의 subscribed가 2024-06-30 기준
#          가입 후 경과일이 100일 이하인 회원 수
# ---------------------------------------------------------------------
mem = pd.read_csv("data/members.csv")
mem["subscribed"] = pd.to_datetime(mem["subscribed"])
mem["days"] = (pd.to_datetime("2024-06-30") - mem["subscribed"]).dt.days
print(len(mem[(mem["days"] >= 0) & (mem["days"] <= 100)]))


# =====================================================================
#  PART 7. 문자열 / 형변환 / 구간화
# =====================================================================

# ---------------------------------------------------------------------
# 문제 24. f4가 'E'로 시작하는 회원의 f1 평균 / f4에 'NF'가 포함된 회원 수
# ---------------------------------------------------------------------
df = pd.read_csv("data/members.csv")
print(round(df[df["f4"].str.startswith("E")]["f1"].mean(), 2))
print(df["f4"].str.contains("NF").sum())

df["id_num"] = df["id"].str.replace("id", "").astype(int)  # 문자 → 숫자
print(df["id_num"].sum())

# ---------------------------------------------------------------------
# 문제 25. age를 10대, 20대 ... 로 구간화 했을 때 가장 인원 많은 연령대
#          (age // 10 * 10 방식 / pd.cut 방식)
# ---------------------------------------------------------------------
df = pd.read_csv("data/members.csv")
df = df[(df["age"] >= 0)]
df["age_group"] = (df["age"] // 10 * 10).astype(int)
print(df["age_group"].value_counts().index[0])

df["age_cut"] = pd.cut(df["age"], bins=[0, 20, 40, 60, 120],
                       labels=["청소년", "청년", "중년", "노년"], right=False)
print(df["age_cut"].value_counts())

# qcut : 동일 개수로 5등분 (등급)
df["f5_q"] = pd.qcut(df["f5"], q=5, labels=[1, 2, 3, 4, 5])
print(df["f5_q"].value_counts().sort_index())


# =====================================================================
#  PART 8. 기출 3~9회형 (wide 데이터 / 연도별 / 비율 / 상관)
# =====================================================================

# ---------------------------------------------------------------------
# 문제 26. [기출 3회형] country.csv: 각 연도에서 Korea보다 값이 큰 국가 수를
#          구하고, 그 수가 가장 많은 연도를 출력 (결측치는 0으로)
# ---------------------------------------------------------------------
df = pd.read_csv("data/country.csv").fillna(0)
cols = ["Japan", "USA", "France", "Brazil", "India"]
df["cnt"] = (df[cols].values > df[["Korea"]].values).sum(axis=1)
print(int(df.sort_values(["cnt", "year"], ascending=[False, True]).iloc[0]["year"]))

# 행 방향 연산 : 연도별 6개국 평균 중 최댓값 연도
df["mean"] = df[["Korea"] + cols].mean(axis=1)
print(df.loc[df["mean"].idxmax(), "year"])

# ---------------------------------------------------------------------
# 문제 27. [기출 4~6회형] crime.csv: 연도별 '검거율 = 검거건수 / 발생건수'
#          (죄종 합계 기준)을 구하고 검거율이 가장 높은 연도와
#          그 연도의 검거건수 합계를 출력
#   → long 형태를 pivot으로 펼치는 게 핵심
# ---------------------------------------------------------------------
df = pd.read_csv("data/crime.csv")
pv = df.pivot_table(index="연도", columns="구분", values="건수", aggfunc="sum")
pv["검거율"] = pv["검거건수"] / pv["발생건수"]
best = pv["검거율"].idxmax()
print(best, pv.loc[best, "검거건수"])

# ---------------------------------------------------------------------
# 문제 28. [기출형] 각 죄종별로 검거율이 가장 높은 연도 (죄종:연도)
# ---------------------------------------------------------------------
pv2 = df.pivot_table(index=["죄종", "연도"], columns="구분", values="건수").reset_index()
pv2["검거율"] = pv2["검거건수"] / pv2["발생건수"]
idx = pv2.groupby("죄종")["검거율"].idxmax()
print(pv2.loc[idx, ["죄종", "연도", "검거율"]])

# ---------------------------------------------------------------------
# 문제 29. melt : country wide → long 변환 후 국가별 총합 1위 국가
# ---------------------------------------------------------------------
df = pd.read_csv("data/country.csv")
long = df.melt(id_vars="year", var_name="country", value_name="value")
print(long.groupby("country")["value"].sum().idxmax())

# ---------------------------------------------------------------------
# 문제 30. [기출형] cars에서 mpg와 상관계수(절대값)가 가장 큰 변수명과
#          그 상관계수를 소수 셋째 자리까지 출력
# ---------------------------------------------------------------------
df = pd.read_csv("data/cars.csv")
corr = df.select_dtypes("number").corr()["mpg"].drop("mpg").abs()
print(corr.idxmax(), round(corr.max(), 3))

# ---------------------------------------------------------------------
# 문제 31. shift / diff / 증감률 : 연도별 Korea 전년 대비 증가율이
#          가장 큰 연도
# ---------------------------------------------------------------------
df = pd.read_csv("data/country.csv")
df["prev"] = df["Korea"].shift(1)
df["rate"] = (df["Korea"] - df["prev"]) / df["prev"]   # = df["Korea"].pct_change()
print(df.loc[df["rate"].idxmax(), "year"])
print(df["Korea"].diff().abs().max())                 # 전년 대비 변화량 최대
print(df["Korea"].cumsum().iloc[-1])                  # 누적합

# ---------------------------------------------------------------------
# 문제 32. merge : members의 city별 평균 f5를 각 회원 행에 붙인 뒤,
#          본인 f5가 city 평균보다 큰 회원 수
# ---------------------------------------------------------------------
df = pd.read_csv("data/members.csv")
city_mean = df.groupby("city")["f5"].mean().reset_index().rename(columns={"f5": "city_f5"})
df = pd.merge(df, city_mean, on="city", how="left")
print((df["f5"] > df["city_f5"]).sum())
# transform 방식이 더 짧다:
# print((df["f5"] > df.groupby("city")["f5"].transform("mean")).sum())


# =====================================================================
#  [마무리] 출력 형식 체크리스트
# =====================================================================
x = 12.3456
print(round(x, 2))      # 12.35  반올림
print(int(x))           # 12     버림(양수 기준) → "정수로 출력"
print(np.floor(x))      # 12.0   내림
print(np.ceil(x))       # 13.0   올림
print(round(x))         # 12     정수 반올림 (주의: 0.5는 짝수쪽, 12.5→12)
# - 문제에서 "소수점 이하 버림" → int(), "반올림하여 정수" → round(x) / int(round(x))
# - 결과값 하나만 print 하라고 하면 다른 print는 지우고 제출!
