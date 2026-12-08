import os
from dotenv import load_dotenv
from groq import Groq

def hello_llm():

    client = Groq(api_key=os.getenv('GROQ_API_KEY'))

    user_query = input("Where should we begin?\n")
    chat_completion = client.chat.completions.create(
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": user_query},
        ],
        model="openai/gpt-oss-20b",  # Or e.g. "openai/gpt-oss-20b"
        temperature=0.5,
    )
    
    print(chat_completion.choices[0].message.content)

if __name__ == "__main__":
    load_dotenv()
    hello_llm()