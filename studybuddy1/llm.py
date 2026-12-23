

import os
from dotenv import load_dotenv

def get_llm():
    load_dotenv()

    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    if provider == "groq":
        from langchain_groq import ChatGroq

        return ChatGroq(
            model="openai/gpt-oss-120b",
            temperature=0.3,
            api_key=os.getenv("GROQ_API_KEY")
        )

    elif provider == "ollama":
        from langchain_ollama import ChatOllama

        return ChatOllama(
            model=os.getenv("OLLAMA_MODEL", "llama3.2:1b"),
            temperature=0.3
        )

    else:
        raise ValueError(f"Unsupported LLM provider: {provider}")
