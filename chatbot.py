import os
from google import genai
from google.genai import types

# The client automatically discovers GOOGLE_API_KEY or GEMINI_API_KEY from your environment
client = genai.Client()

# Define the expert system instructions
jira_expert_instruction = (
    "You are a helpful Jira expert assistant. You help users with Jira issues, "
    "project management questions, and Xray test management. Be concise and practical."
)

# FIXED: Added system_instruction= keyword argument inside the config wrapper
chat = client.chats.create(
    model="gemini-2.5-pro", # Upgraded to the optimal model for complex reasoning
    config=types.GenerateContentConfig(
        system_instruction=jira_expert_instruction
    )
)

print("🚀 Gemini Jira/Xray Expert Chatbot initialized.")
print("Type 'quit' to exit.\n")

while True:
    try:
        user_input = input("You: ")
        if user_input.strip().lower() == "quit":
            print("Goodbye!")
            break
            
        # Skip empty inputs
        if not user_input.strip():
            continue
            
        response = chat.send_message(user_input)
        print(f"Bot: {response.text}\n")
        
    except Exception as e:
        print(f"An error occurred: {e}\n")