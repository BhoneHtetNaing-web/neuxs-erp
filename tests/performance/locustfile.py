from locust import HttpUser, task, between


class NexusERPUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def load_web_client(self):
        self.client.get("/web/login")
