
import pandas as pd

# CSV 파일 불러오기
df = pd.read_csv("scores_2026.csv")

# 데이터 전체 크기 확인
print("데이터 크기:", df.shape)

# 상위 2개 행 확인
print(df.head(2))

# 점수 빈칸 확인
print("점수 빈칸:", df["점수"].isna().sum())

# 중복 행 확인
print("중복 행:", df.duplicated().sum())

# 반 종류 확인
print("반 종류:", df["반"].unique())

# 과목 종류 확인
print("과목 종류:", df["과목"].unique())

# 점수 통계 확인
print(df["점수"].describe())
