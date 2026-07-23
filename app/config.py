from dotenv import load_dotenv
import os

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
USERNAME = os.getenv("USERNAME")
PASSWORD = os.getenv("PASSWORD")

REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "20"))