import os
from dotenv import load_dotenv

from google import genai
from google.genai import types

def main():
    args = os.sys.argv[1:]

    user_prompt = " ".join(args)

    if not args:
        print("Error: No arguments provided.")
        os.sys.exit(1)
    
    load_dotenv()

    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)

    print("Your API Key is:", api_key)
    print("Client initialized:", client)

    messages = [types.Content(role="user", parts=[types.Part(text = user_prompt)])]

    response = client.models.generate_content(
        model = "gemini-2.0-flash-001", 
        contents = messages
    )

    

    print("\nResponse from model:", response.text)
    print("\nPrompt tokens: ", response.usage_metadata.prompt_token_count)
    print("Response tokens: ", response.usage_metadata.candidates_token_count)

if __name__ == "__main__":
    main()

