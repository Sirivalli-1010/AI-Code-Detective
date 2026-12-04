from config import GEMINI_API_KEY, GEMINI_MODEL
from google import genai

print("Checking API configuration...")

if not GEMINI_API_KEY:
    print("API KEY NOT FOUND!")
    exit()

print("API key detected.")
print("Model:", GEMINI_MODEL)

try:
    client = genai.Client(
        api_key=GEMINI_API_KEY
    )

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents="Say Hello AI Code Detective!"
    )

    print("\nSUCCESS!")
    print(response.text)

except Exception as error:
    print("\nCONNECTION FAILED!")
    print(repr(error))