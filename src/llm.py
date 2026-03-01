from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GRO_API_KEY")


class GroqLLM:

    def __init__(self, model_name = 'llama-3.1-8b-instant'):
        self.client = Groq(api_key = api_key)
        self.model_name = model_name

    
    def generate(self, query: str, context: str):
        prompt = f"""
You are a HR Policy assistant for Beat Excellence. 

Answer the question ONLY using the context provided. 
If the answer is not found in the context, say 'The Policy does not mention this.'

context:
{context}

Question:
{query}

Answer:

"""
        
        response = self.client.chat.completions.create(
            model = self.model_name, 
            messages = [
                {"role": "user", "content": prompt}
            ], 
            temperature = 0.4
        )

        return response.choices[0].message.content.strip()