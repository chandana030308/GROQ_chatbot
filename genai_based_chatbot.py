from google import genai
import os
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("api key not set in .env file")
client=genai.Client(api_key=api_key)
response=client.models.generate_content(model="gemini-3.5-flash",
                                        contents="who is Revanth reddy,telangana?")
print(response.text)