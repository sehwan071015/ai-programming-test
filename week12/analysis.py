import pandas as pd


def 정제(df):
    result = df.copy()
    print("시작:", len(result))

    result = result.dropna(subset=["점수"])
    print("점수 결측 행 삭제 후:", len(result))

    result = result.drop_duplicates()
    print("중복 행 삭제 후:", len(result))

    result["반"] = result["반"].str.strip()
    result["과목"] = result["과목"].str.strip()
    print("공백 제거 후:", len(result))

    result = result[result["점수"].between(0, 100)]
    print("점수 범위 밖 행 삭제 후:", len(result))

    return result


def 반별평균(df):
    요약표 = df.groupby("반")["점수"].agg(
        개수="count",
        평균="mean",
        중앙값="median",
        최댓값="max"
    ).round(2)

    print(요약표)
    return 요약표["평균"]

if __name__ == "__main__":
    df = 정제(pd.read_csv("scores_2026.csv"))

    수학 = df[df["과목"] == "수학"]
    print("수학 행 수:", len(수학))

    일반_90점이상 = df[(df["반"] == "1반") & (df["점수"] >= 90)]
    print("1반 90점 이상 행 수:", len(일반_90점이상))

    반별_평균 = df.groupby("반")["점수"].mean()
    print(반별_평균)

    과목_반별_평균 = df.groupby(["과목", "반"])["점수"].mean()
    print(과목_반별_평균)

    반별평균(df)
  
    print("그룹 합의 합:", df.groupby("반")["점수"].sum().sum())
    print("전체 합:", df["점수"].sum())
    print("그룹 개수의 합:", df.groupby("반")["점수"].count().sum())
    print("전체 행 수:", len(df))

    print(df[(df["반"] == "1반") & (df["과목"] == "수학")]["점수"])