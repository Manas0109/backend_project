from fastapi import FastAPI

app = FastAPI(title="Backend Project")


@app.get("/")
async def root():
    return {"message": "Hello from backend_project"}
