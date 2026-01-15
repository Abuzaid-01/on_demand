from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.review import router as review_router
from app.routes.tools import router as tools_router

app = FastAPI(title="OnDemand AI Review System")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Main review flow endpoint
app.include_router(review_router, prefix="/api")

# Custom tool endpoints (hackathon requirement: 3 custom tools)
app.include_router(tools_router, prefix="/tools")

@app.get("/")
def root():
    return {
        "status": "Backend running",
        "agents": 6,
        "custom_tools": 3,
        "endpoints": {
            "review_flow": "/api/review",
            "tools": "/tools",
            "docs": "/docs"
        }
    }
