import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()                                  # reads your .env file into the environment
client = Groq(api_key=os.getenv("GROQ_API_KEY"))   # connects using your key

models = client.models.list()                  # ask Groq: which models can I use?
for m in models.data:
    print(m.id)