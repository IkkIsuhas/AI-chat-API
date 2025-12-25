from fastapi import FastAPI,HTTPException
from app.llm import call_llm
from app.schema import chatRequest,chatResponse

app = FastAPI(title="AI chat")

@app.get("/")
def home():
    return {"message":"Welocme to the AI chat"}

@app.post("/chat",response_model=chatResponse)
async def chat(request: chatRequest):
    try:
        reply = await call_llm(request.message)
        return chatResponse(reply=reply)
    
    except Exception as e:
        raise HTTPException(status_code=500,detail=str(e))