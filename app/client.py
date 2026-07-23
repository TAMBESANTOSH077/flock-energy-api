import httpx

from app.config import BASE_URL, REQUEST_TIMEOUT


class UrjaClient:

    def __init__(self):
        self.client = httpx.Client(
            timeout=REQUEST_TIMEOUT,
            follow_redirects=True
        )

    def login(self, username: str, password: str):

        payload = {
            "username": username,
            "password": password
        }

        response = self.client.post(
            f"{BASE_URL}/login",
            data=payload
        )

        return response.status_code in (200, 302)

    def get(self, endpoint):

        response = self.client.get(
            f"{BASE_URL}{endpoint}"
        )

        response.raise_for_status()

        return response.text