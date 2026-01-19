from pydantic_ai import Agent, RunContext
from pydantic import BaseModel, Field
from typing import List, Optional
import os
from dotenv import load_dotenv

load_dotenv()

# Define the output structure
class DayPlan(BaseModel):
    day: int = Field(description="Day number of the trip")
    activities: List[str] = Field(description="List of activities for the day")
    restaurants: List[str] = Field(description="Recommended restaurants for the day")

class Itinerary(BaseModel):
    destination: str = Field(description="Destination city or country")
    duration: int = Field(description="Duration of the trip in days")
    days: List[DayPlan] = Field(description="Daily itinerary")
    packing_list: List[str] = Field(description="Recommended packing list")
    tips: List[str] = Field(description="Travel tips")

# Configure agent with OpenRouter
# Configure agent with GPT-4o-mini (via Bytez)
agent = Agent(
    'openai:openai/gpt-4o-mini',
    output_type=Itinerary,
    system_prompt='You are WanderAI, an expert travel agent. Create detailed, personalized travel itineraries.',   
)

# @agent.tool_plain
# def get_weather(location: str) -> str:
#     """Get the weather for a location."""
#     # Mock implementation for stability without external API keys for weather
#     return f"The weather in {location} is expected to be sunny with mild temperatures around 20-25°C."

# For dependency injection if needed
class UserPreferences(BaseModel):
    interests: List[str]
    budget: str

@agent.system_prompt
def add_preferences(ctx: RunContext[UserPreferences]) -> str:
    return f"The user is interested in: {', '.join(ctx.deps.interests)}. Their budget is {ctx.deps.budget}."
