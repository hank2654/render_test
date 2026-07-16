from fastapi import FastAPI

app = FastAPI(title="Render Test API")

@app.get("/")
def read_root():
    return {"message": "Hello"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
