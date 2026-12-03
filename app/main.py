from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "healthy", "service": "devops-secure-api"}

@app.get("/health")
def health_check():
    return {"ok": True}
