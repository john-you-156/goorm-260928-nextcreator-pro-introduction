# 연습용 데이터 생성기 (먼저 한 번 실행: python make_data.py)
# 실제 시험처럼 data/ 폴더에 csv를 만들어 둔다.
import os
import numpy as np
import pandas as pd

np.random.seed(2026)
os.makedirs("data", exist_ok=True)

# 1) members.csv : 회원 데이터 (결측치 포함) — 기출 단골 형태
n = 200
cities = ["서울", "부산", "대구", "경기", "인천"]
df = pd.DataFrame({
    "id": [f"id{i:03d}" for i in range(1, n + 1)],
    "age": np.random.randint(15, 75, n).astype(float),
    "city": np.random.choice(cities, n),
    "gender": np.random.choice(["M", "F"], n),
    "f1": np.round(np.random.normal(65, 20, n), 1),
    "f2": np.random.randint(0, 3, n),
    "f3": np.random.choice(["gold", "silver", "vip", np.nan], n, p=[.3, .3, .2, .2]),
    "f4": np.random.choice(["ENFJ", "INFP", "ISTJ", "ESFP", "INTJ"], n),
    "f5": np.round(np.random.uniform(0, 100, n), 2),
    "subscribed": pd.date_range("2024-01-01", periods=n, freq="3D").strftime("%Y-%m-%d"),
    "views": np.round(np.random.exponential(3000, n), 0),
})
df.loc[np.random.choice(n, 40, replace=False), "f1"] = np.nan
df.loc[np.random.choice(n, 10, replace=False), "age"] = np.nan
df.loc[np.random.choice(n, 3, replace=False), "age"] = [-3, 0.5, 100.7]  # 이상한 나이
df.loc[np.random.choice(n, 120, replace=False), "views"] = np.nan          # 결측 많은 컬럼
df.to_csv("data/members.csv", index=False)

# 2) sales.csv : 일자별 매출 데이터 (시계열)
dates = pd.date_range("2022-01-01", "2023-12-31", freq="D")
rows = []
for d in dates:
    for store in ["A", "B", "C"]:
        rows.append([d.strftime("%Y-%m-%d %H:%M"), store,
                     np.random.choice(["사과", "바나나", "포도"]),
                     int(np.random.choice([1000, 1500, 2000, 3000])),
                     int(np.random.poisson(20)),
                     int(np.random.choice([0, 1], p=[.8, .2]))])
sales = pd.DataFrame(rows, columns=["Date", "Store", "Product", "Price", "Qty", "Event"])
sales.to_csv("data/sales.csv", index=False)

# 3) cars.csv : mtcars 비슷한 수치형 데이터 (스케일링/상관/이상치용)
m = 60
cars = pd.DataFrame({
    "model": [f"car{i}" for i in range(m)],
    "mpg": np.round(np.random.normal(20, 6, m), 1),
    "cyl": np.random.choice([4, 6, 8], m),
    "hp": np.random.randint(50, 340, m),
    "wt": np.round(np.random.normal(3.2, 1, m), 3),
    "qsec": np.round(np.random.normal(17.8, 1.8, m), 2),
    "am": np.random.choice([0, 1], m),
})
cars["disp"] = np.round(cars["hp"] * 1.4 + np.random.normal(0, 30, m), 1)
cars.loc[[3, 17], "qsec"] = [30.5, 5.1]  # 이상치
cars.to_csv("data/cars.csv", index=False)

# 4) country.csv : 연도 x 국가 wide 형태 (기출 3회 유형)
years = list(range(2000, 2023))
country = pd.DataFrame({"year": years})
for c in ["Korea", "Japan", "USA", "France", "Brazil", "India"]:
    country[c] = np.random.randint(100, 1000, len(years))
country.loc[[2, 5, 11], "Japan"] = np.nan
country.to_csv("data/country.csv", index=False)

# 5) crime.csv : 범죄 유형별 발생/검거 (기출 4~6회 유형)
crime_rows = []
for y in range(2000, 2023):
    for typ in ["살인", "강도", "절도", "폭력"]:
        occ = int(np.random.randint(100, 5000))
        crime_rows.append([y, typ, "발생건수", occ])
        crime_rows.append([y, typ, "검거건수", int(occ * np.random.uniform(.5, 1.0))])
crime = pd.DataFrame(crime_rows, columns=["연도", "죄종", "구분", "건수"])
crime.to_csv("data/crime.csv", index=False)

print("data/ 폴더에 members, sales, cars, country, crime.csv 생성 완료")
