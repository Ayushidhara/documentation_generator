import google.generativeai as genai
from prompt import SYSTEM_PROMPT

def generate_docs(code, api_key):

    genai.configure(api_key=api_key)

    model = genai.GenerativeModel(
        "gemini-2.5-flash"
    )

    prompt = SYSTEM_PROMPT.format(
        code=code
    )

    response = model.generate_content(
        prompt
    )

    return response.text