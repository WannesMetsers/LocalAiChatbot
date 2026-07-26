from ollama import chat


def ask_ai(message, history):
    response = chat(
        model="llama3",
        messages=history + [
            {
                "role": "user",
                "content": message
            }
        ]
    )

    return response["message"]["content"]