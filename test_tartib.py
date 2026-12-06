kurs = {}


def test_kurs_yuklash():
    kurs["USD"] = 12_650
    assert kurs["USD"] > 0


def test_konvertatsiya():
    assert 100 * kurs["USD"] == 1_265_000
