import pytest


@pytest.mark.parametrize("kenglik", [320, 375, 768, 1280])
def test_gorizontal_aylantirish_yoq(page, kenglik):
    page.set_viewport_size(
        {"width": kenglik, "height": 700})
    page.goto("/")
    eni = page.evaluate(
        "document.documentElement.scrollWidth")
    assert eni <= kenglik
