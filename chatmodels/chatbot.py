from openai import OpenAI
from dotenv import load_dotenv
import os
load_dotenv()

# endpoint = os.getenv("AZURE_PHI_4_REASONING_ENDPOINT")
# api_key = os.getenv("AZURE_PHI_4_REASONING_API_KEY")
# deployment_name = os.getenv("PHI_4_REASONING_DEPLOYMENT_NAME")

endpoint = os.getenv("AZURE_PHI_4_MINI_INSTRUCT_ENDPOINT")
api_key = os.getenv("AZURE_PHI_4_MINI_INSTRUCT_API_KEY")
deployment_name = os.getenv("PHI_4_MINI_INSTRUCT_DEPLOYMENT_NAME")


client = OpenAI(
    base_url=endpoint,
    api_key=api_key
)

completion = client.chat.completions.create(
    model=deployment_name,
    messages=[
        { "role": "user", "content": "What is the capital of France?",}
    ],
)

print(completion.choices[0].message)