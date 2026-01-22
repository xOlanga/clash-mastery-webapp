import os
from dotenv import load_dotenv

load_dotenv()

CLASH_API_KEY = os.getenv("CLASH_API_KEY")
CLASH_API_BASE = "https://api.clashroyale.com/v1"
