from dotenv import load_dotenv
from google import genai
from pathlib import Path
import os

arquivo_env = Path(__file__).parent.parent / ".env"

load_dotenv(arquivo_env)

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

print("Cliente criado.")

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Responda apenas: API funcionando."
)

print("\nRESPOSTA:")
print(response.text)