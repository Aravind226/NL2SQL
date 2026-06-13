import os
from dotenv import load_dotenv
import ollama

load_dotenv()

# Change this to switch providers
LLM_PROVIDER = os.getenv("LLM_PROVIDER","ollama")
# LLM_PROVIDER = "ollama"


def generate_sql(prompt: str) -> str:
    """
    Main function used by the rest of the application.
    It delegates to whichever LLM provider is selected.
    """

    if LLM_PROVIDER == "gemini":
        return _generate_with_gemini(prompt)

    elif LLM_PROVIDER == "ollama":
        return _generate_with_ollama(prompt)

    else:
        raise ValueError(f"Unknown provider: {LLM_PROVIDER}")
    
def review_query(prompt: str)->str:
    """
    Reviews the sql query generated and checks if it is correct or not
    """

    if LLM_PROVIDER == "gemini":
        return _generate_with_gemini(prompt)

    elif LLM_PROVIDER == "ollama":
        return _generate_with_ollama(prompt)

    else:
        raise ValueError(f"Unknown provider: {LLM_PROVIDER}")


def _generate_with_gemini(prompt: str) -> str:
    from google import genai

    client = genai.Client(
        api_key=os.getenv("GEMINI_API_KEY")
    )

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text.strip()


def _generate_with_ollama(prompt: str) -> str:

    response = ollama.chat(
        model="llama3:latest",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        think=False
    )

    return response["message"]["content"].strip()