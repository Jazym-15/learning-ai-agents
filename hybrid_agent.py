import os
import ollama
from google import genai
from dotenv import load_dotenv

# 1. Load your Gemini API Key safely
load_dotenv()

def call_llama(prompt):
    """Runs the model locally on your machine."""
    response = ollama.chat(model='llama3', messages=[{'role': 'user', 'content': prompt}])
    return response['message']['content']

def call_gemini(prompt):
    """Runs the model on Google's Cloud."""
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    response = client.models.generate_content(model='gemini-2.5-flash', contents=prompt)
    return response.text

if __name__ == "__main__":
    test_prompt = "Give me a one-sentence tip for a Computer Science student."
    
    print(f"--- Llama 3 (Local) ---\n{call_llama(test_prompt)}\n")
    print(f"--- Gemini (Cloud) ---\n{call_gemini(test_prompt)}")