import pytest

from measurement import is_qualified

@pytest.mark.parametrize(
    "value, expected",
    [
        (9.94, False),
        (9.95, True),
        (10.00, True),
        (10.05, True),
        (10.06, False)
    ]
)
def test_boundary(value, expected):

    assert is_qualified(
        value, 9.95, 10.05
    ) == expected

def test_invalid_limits():

    with pytest.raises(ValueError):
        is_qualified(10.00, 10.05, 9.95)

@pytest.mark.parametrize(
    "value",
    [
        float("nan"),
        float("inf"),
        float("-inf")
    ]
)
def test_non_finite(value):

    with pytest.raises(ValueError):
        is_qualified(value, 9.95, 10.05)
