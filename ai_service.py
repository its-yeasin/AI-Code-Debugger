from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

def find_issue(image):
    prompt = f"Debug code from given screenshot. find the issue and give it as response. ensure markdown response and within 150 words. note: dont give any solution just the issue"
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[image, prompt]
    )

    return response.text


def debug_code(image, solve_type):
    prompt = f"Debug code from given screenshot. provide {solve_type} for the code. ensure markdown response. note: only provide {solve_type}"
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[image, prompt]
    )

    return response.text

