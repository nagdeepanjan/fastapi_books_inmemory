from fastapi import FastAPI

app = FastAPI()

books=[
    {"id":1, "title":"encyclopedia of space", "author":"Ian Ridpath"},
    {"id":2, "title":"cosmos", "author":"Carl Sagan"},
    {"id":3, "title":"a brief history of time", "author":"Stephen Hawking"},
    {"id":4, "title":"the planets", "author":"Dava Sobel"},
    {"id":5, "title":"the elegant universe", "author":"Brian Greene"},
    {"id":6, "title":"pale blue dot", "author":"Carl Sagan"},
    {"id":7, "title":"astrophysics for people in a hurry", "author":"Neil deGrasse Tyson"}
]

authors=[]

@app.get("/")
def read_root():
    return {"message": "Hello World"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/books")
def get_books(author: str | None = None, limit: int = 10):  # using Query String
    results = books
    if author:
        results = [b for b in books if b["author"] == author]
    return results[:limit]

@app.get("/authors")
def get_authors():
    for book in books:
        if book["author"] not in authors:
            authors.append(book["author"])
    return authors

@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    return {"error": "book not found"}

@app.get("/authors/{author_name}")
def get_authors(author_name: str):
    matches = [book for book in books if author_name.lower() == book["author"].lower()]
    return matches

