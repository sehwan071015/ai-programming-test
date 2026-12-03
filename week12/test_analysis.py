from pathlib import Path

import pandas as pd

from analysis import 정제, 반별평균


folder = Path(__file__).parent
scores_df = pd.read_csv(folder / "scores_2026.csv")
mini_df = pd.read_csv(folder / "mini.csv")

clean_scores_df = 정제(scores_df)
clean_mini_df = 정제(mini_df)


def test_scores_csv_has_100_clean_rows():
    assert len(clean_scores_df) == 100


def test_clean_classes_are_1반_and_2반():
    assert set(clean_scores_df["반"].unique()) == {"1반", "2반"}


def test_class_score_sums_equal_total_score_sum():
    class_score_sum = clean_scores_df.groupby("반")["점수"].sum().sum()
    total_score_sum = clean_scores_df["점수"].sum()
    assert class_score_sum == total_score_sum


def test_mini_csv_1반_average_is_80():
    averages = 반별평균(clean_mini_df)
    assert averages["1반"] == 80.0