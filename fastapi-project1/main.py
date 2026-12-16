from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def home():
    return {"message":"My first api is working"}

@app.get("/about")
def about():
    return {"project":"low risk model", "version":"1.0"}