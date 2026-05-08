import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

model = genai.GenerativeModel("gemini-2.5-flash")

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

genai.configure(api_key=GOOGLE_API_KEY)

def summarize_text(text):

    prompt = f"""   
    Summarize this documet:

    {text}
    """
    response = model.generate_content(prompt)

    return response.text