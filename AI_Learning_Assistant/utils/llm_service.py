import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"   # Change if you downloaded another model

def generate_response(prompt):
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": "llama3.2:3b",
                "prompt": prompt,
                "stream": False
            }
        )

        result = response.json()

        if "response" in result:
            return result["response"]
        else:
            return "Error: No response from model."

    except Exception as e:
        return f"Connection Error: {str(e)}"
