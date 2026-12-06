from axe_playwright_python.sync_playwright import Axe


def test_kirish_qulayligi(page):
    page.goto("/")
    natija = Axe().run(page)
    hisobot = natija.generate_report()
    assert natija.violations_count == 0, hisobot
