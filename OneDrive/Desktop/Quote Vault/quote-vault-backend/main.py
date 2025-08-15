from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

quotes = []

@app.get("/")
def read_root():
    return {"message": "Quote Vault backend is running 🚀"}

@app.get("/quotes")
def get_quotes():
    return quotes

@app.post("/quotes")
async def add_quote(request: Request):
    data = await request.json()
    quote = data.get("quote")
    if quote:
        quotes.append(quote)
        return {"message": "Quote added"}
    raise HTTPException(status_code=400, detail="No quote provided")

@app.delete("/quotes/{quote_id}")
def delete_quote(quote_id: int):
    if 0 <= quote_id < len(quotes):
        removed = quotes.pop(quote_id)
        return {"message": f"Deleted quote: {removed}"}
    raise HTTPException(status_code=404, detail="Quote not found")