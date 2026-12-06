# Hamyon – “Dasturiy ta’minotni testlash” darsligi uchun o‘quv ilovasi

Bu ombor “Dasturiy ta’minotni testlash” darsligining VI–VII boblarida ishlatiladigan kichik o‘quv veb-ilovasi va uning barcha testlarini o‘z ichiga oladi. Ilova elektron hamyonni taqlid qiladi: kirish sahifasi, balans va boshqa kartaga pul o‘tkazish. Unda haqiqiy pul, haqiqiy karta yoki shaxsiy ma’lumot yo‘q.

Kirish uchun o‘quv ma’lumotlari: telefon `901234567`, parol `Hamyon2026`.

## O‘rnatish va ishga tushirish

Python 3.12 yoki undan yangi versiya kerak.

1. Omborni yuklab oling (`git clone` yoki “Code → Download ZIP”) va papkaga kiring.
2. Virtual muhit yarating va faollashtiring:
   ```
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # Linux, macOS
   ```
3. Kutubxonalar va brauzerni o‘rnating:
   ```
   pip install -r requirements.txt
   playwright install chromium
   ```
4. Ilovani ishga tushiring va brauzerda http://localhost:5000 manzilini oching:
   ```
   python app.py
   ```
5. Ikkinchi terminalda (virtual muhit faollashtirilgan holda) testlarni ishga tushiring:
   ```
   pytest tests_unit        # unit testlar (V va VII bob)
   pytest tests_api         # API testlari (6.4)
   pytest tests tests_ui    # UI testlari (6.2, 6.3)
   pytest                   # hammasi birga
   ```

## Papkalar tuzilishi

| Papka yoki fayl | Mazmuni | Darslikda |
|---|---|---|
| `app.py`, `komissiya.py`, `templates/` | Flask ilovasi | VI bob |
| `pages.py` | Page Object sinflari | 6.2 |
| `tests/` | Playwright testlari: kirish va o‘tkazma | 6.2 |
| `tests_ui/` | Ekran o‘lchamlari, vizual regressiya, qulaylik (axe) | 6.3 |
| `tests_api/` | requests + pytest bilan API testlari | 6.4 |
| `postman/` | Postman kolleksiyasi va muhit fayli | 6.4 |
| `yuklama/` | Locust ssenariysi va stress testi | 6.5 |
| `tests_unit/` | Komissiya funksiyasining unit testlari | 7.1 |
| `konveyer.sh` | To‘rt bosqichli konveyer skripti | 7.1 |
| `.github/workflows/testlar.yml` | GitHub Actions ish oqimi | 7.2 |
| `tests_flaky/` | Ataylab beqaror qilingan testlar (asosiy to‘plamga kirmaydi) | 7.3 |

## API

| Metod va manzil | Tana (JSON) | Javob |
|---|---|---|
| `POST /api/kirish` | `{"telefon": "...", "parol": "..."}` | 200 yoki 401 |
| `GET /api/balans` | – | 200 `{"balans": 500000}` yoki 401 |
| `POST /api/otkazma` | `{"summa": 100000}` | 200 `{"balans": ...}`, 400 yoki 401 |

## Eslatmalar

- `tests_ui/test_vizual.py` sahifani `etalon/kirish.png` rasmi bilan solishtiradi. Shriftlar har bir kompyuterda biroz boshqacha chiziladi, shuning uchun bu test birinchi marta o‘tmasligi mumkin. Bunda testni bir marta ishga tushiring, hosil bo‘lgan `yangi.png` ni tekshirib, uni `etalon/kirish.png` o‘rniga ko‘chiring.
- `tests_flaky/` papkasidagi testlar 7.3-mavzu uchun ataylab beqaror yozilgan. Ular `pytest-repeat` va `pytest-randomly` plaginlari bilan alohida ishga tushiriladi: `pytest tests_flaky/test_vaqt.py --count 20`.
- Yuklama testlari uchun `pip install locust` kerak. Ular faqat o‘z kompyuteringizdagi ilovaga beriladi.
- `konveyer.sh` Linux, macOS yoki Windows dagi Git Bash da ishlaydi.
- Ilovaning dastlabki versiyasida bo‘lgan xatolar (mobil ekranda gorizontal aylantirish, “yuz ming” summasida server xatosi va boshqalar) darslikda topilgan va bu versiyada tuzatilgan.
