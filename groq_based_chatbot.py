import os
from groq import Groq
from dotenv import load_dotenv
#purpose of dotenv is to access global api keys
#from the .env file which local directory has.
load_dotenv() #used to access api keys from .env file
#read api keys from .env
api_key=os.getenv("GROQ_API_KEY")
#api key validation
if not api_key:
    raise ValueError("Please set the GROQ_API_KEY environment variable.")
#client
client=Groq(api_key=api_key)
#response
response=client.chat.completions.create(model="openai/gpt-oss-20b",
                                        messages=[{"role":"system","content":"what color is the apple?"}])
print(response.choices[0].message.content)