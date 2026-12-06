from PIL import Image, ImageChops


def test_kirish_korinishi(page):
    page.set_viewport_size({"width": 375, "height": 420})
    page.goto("/")
    page.screenshot(path="yangi.png")
    etalon = Image.open("etalon/kirish.png")
    yangi = Image.open("yangi.png")
    farq = ImageChops.difference(etalon, yangi)
    assert farq.getbbox() is None
