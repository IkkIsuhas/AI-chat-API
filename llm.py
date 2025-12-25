import os
import httpx
from dotenv import load_dotenv

load_dotenv()

api_key=os.getenv("OPENROUTER_API_KEY")
model=os.getenv("model")

if not api_key:
    raise RuntimeError("missing openrouter api key")

URL = "https://openrouter.ai/api/v1/chat/completions"
# print(model)

async def call_llm(message: str) -> str:
    header={
        "Authorization": f"Bearer {api_key}",
        "Content_Type": "application/json",
    }
    
    payload = {
        "model":model,
        "messages":[
            {"role":"user","content":message}
        ]
    }

    async with httpx.AsyncClient(timeout=30) as client:
        response= await client.post(URL,headers=header,json=payload)
        print("STATUS:", response.status_code)
        print("RAW BODY:", response.text)
        response.raise_for_status()
        data = response.json()
    try:
        return data["choices"][0]["message"]["content"]
    except Exception:
        raise RuntimeError(f"Unexpected OpenRouter response: {data}")