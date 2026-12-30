from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello!"}

@app.get("/books/{book_id}")
def get_book(book_id: int, lang: str = "he"):
    return {"id": book_id, "lang": lang}
