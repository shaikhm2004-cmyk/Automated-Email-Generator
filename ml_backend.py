import os
from google import genai
import logging

class ml_backend:

    def generate_email(self, userPrompt="Write me a professionally sounding email", start="Dear", word_limit = 750):
        """Generate an email using Gemini API with a certain prompt and starting sentence"""
        api = 'AIzaSyAQRbWfsxR_NdAZPvySC6osfX6HP3Fuzwk'  # Gemini API Key

        try:
            client = genai.Client(api_key=api)
            prompt = f"{userPrompt}. Start with: '{start}'. Limit the response to {word_limit} words."
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )
            return response.text

        except Exception as e:
            logging.exception("Error generating email")
            return f"Error generating email: {str(e)}"

    def replace_spaces_with_pluses(self, sample):
        """Returns a string with each space being replaced with a plus for email hyperlink formatting"""
        return sample.replace(' ', '+').replace('\n', '+')