
import pandas as pd


# 데이터 정제 함수
def 정제(df):
    df = df.copy()

    print("시작:", len(df))

    # 1. 빈 점수 제거
    df = df.dropna(subset=["점수"])
    print("빈 칸 제거:", len(df))

    # 2. 중복 행 제거
    df = df.drop_duplicates()
    print("중복 제거:", len(df))

    # 3. 반과 과목의 공백 제거
    df["반"] = df["반"].str.strip()
    df["과목"] = df["과목"].str.strip()

    # 4. 점수 범위 확인
    df = df[(df["점수"] >= 0) & (df["점수"] <= 100)]
    print("범위 밖 제거:", len(df))

    return df


# 반별 평균 반환 함수
def 반별평균(df):
    return df.groupby("반")["점수"].mean()


# 직접 실행할 때만 아래 코드 실행
if __name__ == "__main__":

    # 1. CSV 불러오기
    df = pd.read_csv("scores_2026.csv")

    # 2. 데이터 정제
    clean_df = 정제(df)

    print("\n정제된 데이터 크기:", clean_df.shape)
    print("반 종류:", sorted(clean_df["반"].unique()))
    print("과목 종류:", sorted(clean_df["과목"].unique()))

    # 3. 수학 과목 필터링
    math_df = clean_df[clean_df["과목"] == "수학"]

    print("\n수학 과목 데이터")
    print(math_df)
    print("수학 과목 행 수:", len(math_df))

    # 4. 1반 90점 이상 필터링
    high_score_df = clean_df[
        (clean_df["반"] == "1반") & (clean_df["점수"] >= 90)
    ]

    print("\n1반 90점 이상 데이터")
    print(high_score_df)

    # 5. 반별 평균
    class_avg = 반별평균(clean_df)

    print("\n반별 평균")
    print(class_avg)

    # 6. 과목과 반별 평균
    subject_class_avg = clean_df.groupby(
        ["과목", "반"]
    )["점수"].mean()

    print("\n과목 및 반별 평균")
    print(subject_class_avg)

    # 7. 반별 통계량
    class_stats = clean_df.groupby("반")["점수"].agg(
        ["count", "mean", "median", "max"]
    )

    print("\n반별 통계량")
    print(class_stats.round(2))

    # 8. 전체 점수 합계 검증
    total_sum = clean_df["점수"].sum()
    group_sum = clean_df.groupby("반")["점수"].sum().sum()

    print("\n전체 점수 합계:", total_sum)
    print("그룹별 점수 합계:", group_sum)
    print("합계 일치 여부:", total_sum == group_sum)

    print("전체 학생 수:", len(clean_df))
    print("그룹별 학생 수:", clean_df.groupby("반")["점수"].count().sum())

    # 9. mini.csv 검증
    mini_df = pd.read_csv("mini.csv")
    mini_clean = 정제(mini_df)

    print("\nmini.csv 정제 결과")
    print(mini_clean)

    print("\nmini.csv 반별 평균")
    print(반별평균(mini_clean))
