from fastapi import FastAPI

app = FastAPI(
    title="DevStudio AI API",
    version="1.0.0",
    description="AI Workspace Backend"
)

@app.get("/")
async def root():
    return {
        "status": "success",
        "message": "Welcome to DevStudio AI 🚀"
    }