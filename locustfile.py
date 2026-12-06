from locust import HttpUser, task, between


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
