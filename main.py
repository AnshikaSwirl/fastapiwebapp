from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to Anshika’s FastAPI app on Azure!"}

@app.get("/greet/{name}")
def greet(name: str):
    return {"message": f"Hello, {name}! Nice to meet you 👋"}
