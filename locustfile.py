from locust import HttpUser, task, between

api_key = None

prompts = [
    "Explain the difference between prefill and decode in one sentence.",
    "List three practical reasons to use a model gateway.",
    "Give a short example of a fallback scenario for an LLM api.",
]


class GatewayUser(HttpUser):
    wait_time = between(0.2, 0.8)

    def on_start(self):
        global api_key
        import os
        api_key = os.environ["LITELLM_MASTER_KEY"]

    @task
    def generate(self):
        import random
        self.client.post(
            "/v1/chat/completions",
            headers={"Authorization": f"Bearer {api_key}"},
            json={
                "model": "chat",
                "messages": [{"role": "user", "content": random.choice(prompts)}],
                "max_tokens": 1,
                "temperature": 0,
            },
            name="chat",
        )
