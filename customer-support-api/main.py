
from fastapi import FastAPI

# Create FastAPI application
app = FastAPI(
    title="Customer Support API",
    description="My first FastAPI application",
    version="1.0.0"
)

# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Customer Support API"
    }

# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


