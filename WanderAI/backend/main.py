import os
from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from fastapi.middleware.cors import CORSMiddleware

from agent import agent, UserPreferences, Itinerary

from fastapi.middleware.cors import CORSMiddleware

# Debug: Print the allowed origin
app = FastAPI(title="WanderAI API")

# Configure CORS
# We use a regex to allow all Vercel deployments (production and preview) to access the backend.
# We also allow localhost for local development.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_origin_regex="https://.*\.vercel\.app",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TripRequest(BaseModel):
    destination: str
    duration: int
    interests: List[str]
    budget: str

@app.post("/api/plan", response_model=Itinerary)
async def plan_trip(request: TripRequest):
    """
    Generate a travel itinerary based on user preferences.
    """
    try:
        # Run the agent
        # We need to ensure OPENAI_API_KEY is set in environment
        if not os.getenv("OPENAI_API_KEY"):
            # For demonstration purposes, if no key, we might want to return a mock or error
            # But usually we should error if the agent can't run.
            pass

        deps = UserPreferences(interests=request.interests, budget=request.budget)
        
        prompt = f"Plan a {request.duration}-day trip to {request.destination}."
        
        # Add max_tokens to avoid provider limits
        result = await agent.run(prompt, deps=deps, model_settings={'max_tokens': 4000})
        return result.output
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"Error processing request: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health_check():
    return {"status": "ok"}
