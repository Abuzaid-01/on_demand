import os
from dotenv import load_dotenv

load_dotenv()

ONDEMAND_API_KEY = os.getenv("ONDEMAND_API_KEY")
ONDEMAND_BASE_URL = os.getenv("ONDEMAND_BASE_URL")
