
import json
import urllib.request

def ask_ollama(question):
    print("Welcome to the Ollama AI assistant!")
    url = "http://localhost:11434/api/generate"

    data = {
        "model": "qwen3:0.6b",
        "prompt": question,
        "stream": False
    }

    request = urllib.request.Request(
        url,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    with urllib.request.urlopen(request, timeout=120) as response:
        result = json.loads(response.read().decode("utf-8"))

    return result["response"]


if __name__ == "__main__":
    question = input("Enter your question: ")

    answer = ask_ollama(question)

    print("\nAI Answer:")
    print(answer)
