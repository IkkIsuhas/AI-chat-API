from pydantic import BaseModel, Field

class chatRequest(BaseModel):
    message: str = Field(...,description="Enter your prompt")

class chatResponse(BaseModel):
    reply: str