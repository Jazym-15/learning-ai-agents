import ollama # type: ignore

print("🤖 Local Agent is starting up...")

try:
    response = ollama.chat(model='llama3', messages=[
        {
            'role': 'user',
            'content': 'Write a 1-sentence welcome message for a new AI developer.',
        },
    ])
    print("\n--- Agent Response ---")
    print(response['message']['content'])
except Exception as e:
    print(f"Error: {e}")