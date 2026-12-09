
import asyncio
import os
from dotenv import load_dotenv
from openai import AsyncOpenAI

print("Step 1: Starting test")

load_dotenv(override=True)

print("Step 2: Environment loaded")
print("BASE_URL:", os.getenv("BASE_URL"))
print("MODEL:", os.getenv("MODEL"))
print("API_KEY loaded:", bool(os.getenv("API_KEY")))


async def main():
    print("Step 3: Creating Groq client")

    client = AsyncOpenAI(
        base_url=os.getenv("BASE_URL"),
        api_key=os.getenv("API_KEY")
    )

    print("Step 4: Sending request to Groq")

    response = await client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {"role": "user", "content": "Say hello"}
        ],
        temperature=0
    )

    print("Step 5: Response received")
    print(response.choices[0].message.content)


asyncio.run(main())
