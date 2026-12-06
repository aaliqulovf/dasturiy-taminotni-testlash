from locust import HttpUser, task, between
from locust import LoadTestShape


class HamyonMijozi(HttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        self.client.post("/api/kirish", json={
            "telefon": "901234567",
            "parol": "Hamyon2026"})

    @task(5)
    def balans(self):
        self.client.get("/api/balans")

    @task(1)
    def otkazma(self):
        self.client.post("/api/otkazma",
                         json={"summa": 10_000})


class Zinapoya(LoadTestShape):
    def tick(self):
        t = self.get_run_time()
        soni = (int(t // 30) + 1) * 250
        if soni > 3000:
            return None
        return soni, 100
