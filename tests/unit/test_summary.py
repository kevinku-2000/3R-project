"""Tests for summary statistics."""

import pytest

from three_r_project.analysis import summarize_data


def test_summary_rejects_non_numeric_data():
    """非數值資料應提供清楚的錯誤訊息。"""
    with pytest.raises(ValueError, match="資料必須是數值"):
        summarize_data([1, "abc", 3])


@pytest.mark.parametrize(
    "data, expected_mean, expected_variance",
    [
        ([1, 2, 3, 4, 5], 3.0, 2.5),
        ([2, 2, 2], 2.0, 0.0),
        ([-1, 1], 0.0, 2.0),
    ],
)
def test_summary_statistics(data, expected_mean, expected_variance):
    """確認平均數與樣本變異數。"""
    result = summarize_data(data)

    assert result["mean"] == pytest.approx(expected_mean)
    assert result["variance"] == pytest.approx(expected_variance)


@pytest.mark.parametrize("data", [[], [1]])
def test_summary_requires_two_values(data):
    """樣本變異數至少需要兩筆資料。"""
    with pytest.raises(ValueError, match="至少需要兩筆資料"):
        summarize_data(data)
