from fastapi import FastAPI

app = FastAPI(
    title="Flock Energy API",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Flock Energy API Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }