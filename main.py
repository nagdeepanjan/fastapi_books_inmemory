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

@app.get("/")
def read_root():
    return {"message": "Hello World"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

