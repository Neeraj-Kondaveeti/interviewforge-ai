from fastapi import FastAPI

app = FastAPI(
    title="InterviewForge AI",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "InterviewForge API Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }