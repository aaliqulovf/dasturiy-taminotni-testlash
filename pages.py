from playwright.sync_api import Page


class KirishSahifasi:
    def __init__(self, page: Page):
        self.page = page
        self.telefon = page.get_by_label("Telefon raqam")
        self.parol = page.get_by_label("Parol")
        self.tugma = page.get_by_role(
            "button", name="Kirish")
        self.xato = page.get_by_role("alert")

    def och(self):
        self.page.goto("/")

    def kir(self, telefon, parol):
        self.telefon.fill(telefon)
        self.parol.fill(parol)
        self.tugma.click()


class HamyonSahifasi:
    def __init__(self, page: Page):
        self.page = page
        self.karta = page.get_by_label("Qabul qiluvchi karta")
        self.summa = page.get_by_label("Summa")
        self.tugma = page.get_by_role("button", name="O‘tkazish")
        self.balans = page.get_by_test_id("balans")
        self.xabar = page.get_by_role("status")

    def otkaz(self, karta, summa):
        self.karta.fill(karta)
        self.summa.fill(str(summa))
        self.tugma.click()
