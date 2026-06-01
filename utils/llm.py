import os
from dotenv import load_dotenv

load_dotenv()

def load_llm():
    """
    Loads the appropriate Large Language Model.
    Attempts to use Groq with Llama 3.3 if groq_api_key is present,
    otherwise falls back to ChatGoogleGenerativeAI (Gemini).
    """
    # Check for Groq API Key (both lower and uppercase environments)
    groq_key = os.getenv("groq_api_key") or os.getenv("GROQ_API_KEY")
    
    if groq_key:
        from langchain_groq import ChatGroq
        # Using the advanced Llama-3.3-70b-versatile model for outstanding reasoning capabilities
        return ChatGroq(
            model="llama-3.3-70b-versatile",
            groq_api_key=groq_key,
            temperature=0.3
        )
    
    # Standard LangChain Gemini loader
    from langchain_google_genai import ChatGoogleGenerativeAI
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=0.3
    )