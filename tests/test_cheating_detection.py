import pytest
import modules.cheating_detection as cheating


@pytest.mark.parametrize(
    ("dealer_coefficients", "interpolated_coefficients", "expected"),
    [
        ([1, 1], [1, 1], False),
        ([1, 1], [2, 3], True),
    ],
)
def test_is_cheater_found(
    dealer_coefficients, interpolated_coefficients, expected, monkeypatch
):
    monkeypatch.setattr(cheating.shamir, "PRIME", 101)
    monkeypatch.setattr(
        cheating.shamir,
        "get_interpolation_coefficients",
        lambda points, shares: interpolated_coefficients,
    )

    assert cheating._isCheaterFound(
        dealer_coefficients, (1, 2), (10, 20)
    ) is expected


@pytest.mark.parametrize(
    ("cheater_results", "expected"),
    [
        ([False, False, False], False),
        ([False, True, False], True),
    ],
)
def test_is_there_cheating(cheater_results, expected, monkeypatch):
    results = iter(cheater_results)
    calls = []

    def fake_is_cheater_found(dealer_coefficients, points, shares):
        calls.append((points, shares))
        return next(results)

    monkeypatch.setattr(cheating, "_isCheaterFound", fake_is_cheater_found)

    point_of_shares = [(1, 10), (2, 20), (3, 30)]
    result = cheating.isThereCheating(
        dealer_coefficients=[1, 1],
        point_of_shares=point_of_shares,
        threshold=2,
    )

    assert result is expected

    # It checks combinations in order and returns early when cheating is found.
    expected_calls = 3 if not expected else cheater_results.index(True) + 1
    assert len(calls) == expected_calls
