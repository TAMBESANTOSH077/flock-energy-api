import httpx

from app.config import BASE_URL, USERNAME, PASSWORD, REQUEST_TIMEOUT


class PortalAuth:

    def __init__(self):
        self.client = httpx.Client(
            timeout=REQUEST_TIMEOUT,
            follow_redirects=True
        )

    def login(self):

        payload = {
            "username": USERNAME,
            "password": PASSWORD
        }

        response = self.client.post(
            f"{BASE_URL}/login",
            data=payload
        )

        return response.status_code in (200, 302)