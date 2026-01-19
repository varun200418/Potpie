import asyncio
import os
from dotenv import load_dotenv
from agent import agent, UserPreferences

load_dotenv()

async def main():
    print("Testing agent...")
    try:
        deps = UserPreferences(interests=["Food", "History"], budget="Moderate")
        # Add max_tokens to avoid Bytez 32k limit error
        result = await agent.run("Plan a 1-day trip to Tokyo.", deps=deps, model_settings={'max_tokens': 1000})
        print("Success!")
        print(f"Output type: {type(result.output)}")
        print(f"Output: {result.output}")
        # print(result.data)
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(main())
