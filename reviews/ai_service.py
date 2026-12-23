from google import genai
from django.conf import settings



def test_gemini_connection():
    client = genai.Client(api_key=settings.GEMINI_API_KEY)
    response = client.models.generate_content(model='gemini-3.5-flash-lite',contents='Say Hello. I am testing my Django AI Code Review Assistant.')
    return response.text