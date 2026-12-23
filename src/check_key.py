import os
from dotenv import load_dotenv

load_dotenv()
print(len(os.getenv("NASS_API_KEY")))