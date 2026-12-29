
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("ERROR: API key not found. Check your .env file.")
else:
    try:
        client = Groq(api_key=api_key)

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "user",
                    "content": "Reply only: Agent Byte connection successful!"
                }
            ]
        )

        print("\n========== GROQ CONNECTION TEST ==========")
        print(response.choices[0].message.content)
        print("==========================================")

    except Exception as error:
        print("\nGroq connection failed:")
        print(error)
