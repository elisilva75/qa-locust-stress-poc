from locust import HttpUser, task, between


class StressUser(HttpUser):
    """
    Usuário virtual para POC de testes de stress usando a API pública httpbin.org.
    """
    wait_time = between(1, 3)
    host = "https://httpbin.org"

    @task(3)
    def get_simple(self):
        """ Requisição GET simples """
        self.client.get("/get", name="GET /get")

    @task(2)
    def post_with_payload(self):
        """ Requisição POST simulando envio de JSON """
        payload = {
            "user": "eliana",
            "role": "QA Senior",
            "poc": "stress_test"
        }
        self.client.post("/post", json=payload, name="POST /post")

    @task(1)
    def delayed_endpoint(self):
        """ Endpoint com atraso de 2 segundos """
        self.client.get("/delay/2", name="GET /delay/2 (2s)")
