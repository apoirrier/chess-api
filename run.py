import uvicorn

from app.config import settings

PORT = settings.port

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=PORT,
    )
