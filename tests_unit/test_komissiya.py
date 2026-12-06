import pytest
from komissiya import komissiya


@pytest.mark.parametrize("summa, kutilgan", [
    (1, 500),
    (49_999, 500),
    (50_000, 500),
    (50_100, 501),
    (1_000_000, 10_000),
])
def test_chegaralar(summa, kutilgan):
    assert komissiya(summa) == kutilgan


@pytest.mark.parametrize("summa", [0, -100])
def test_notogri_summa(summa):
    with pytest.raises(ValueError):
        komissiya(summa)
