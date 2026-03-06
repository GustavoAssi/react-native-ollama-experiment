import httpx
import json
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel


app = FastAPI()


app.add_middleware(
	CORSMiddleware, 
	allow_origins=["*"], 
	allow_credentials=True, 
	allow_methods=["*"], 
	allow_headers=["*"]
)


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3"


class ChatRequest(BaseModel):
	message: str
	stream: bool = False


@app.get("/")
async def root():
	return {"status": "API rodando"}


@app.post("/chat")
async def chat(request: ChatRequest):

	if request.stream:
		return StreamingResponse(
			stream_ollama(request.message), 
			media_type="text/plain"
		)
	
	async with httpx.AsyncClient(timeout=None) as client:
		try:
			response = await client.post(
				OLLAMA_URL, 
				json={
					"model": MODEL_NAME, 
					"prompt": request.message, 
					"stream": False
				}
			)
			response.raise_for_status()
		except httpx.RequestError as e:
			raise HTTPException(status_code=500, detail=f"Erro ao conectar com o ollama: {e}")
		
	data = response.json()
	return {"response": data["response"]}


async def stream_ollama(message: str):
    async with httpx.AsyncClient(timeout=None) as client:
        async with client.stream(
            "POST",
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": message,
                "stream": True
            }
        ) as response:

            async for line in response.aiter_lines():
                if line:
                    try:
                        data = json.loads(line)

                        if "response" in data:
                            yield data["response"]

                    except json.JSONDecodeError:
                        pass