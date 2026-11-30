from pathlib import Path
from dotenv import load_dotenv
from google import genai
import os


arquivo_env = (
    Path(__file__).parent.parent / ".env"
)

load_dotenv(arquivo_env)

print("API:", os.getenv("GOOGLE_API_KEY")[:10] + "...")

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

for model in client.models.list():
    print(model.name)