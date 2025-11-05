import openai
import time
from config import Config
from utils.logger import log_error


class OpenAIClient:
    def __init__(self):
        self.api_key = Config.OPENAI_API_KEY
        openai.api_key = self.api_key

    def get_completion(self, prompt, temperature=0.7, max_retries=3):
        for attempt in range(max_retries):
            try:
                response = openai.ChatCompletion.create(
                    model="gpt-3.5-turbo",
                    messages=[{"role": "user", "content": prompt}],
                    temperature=temperature,
                    max_tokens=500
                )
                return response.choices[0].message.content

            except openai.error.RateLimitError:
                wait_time = (attempt + 1) * 2
                print(f"⚠️ Rate limit, waiting {wait_time}s...")
                time.sleep(wait_time)

            except Exception as e:
                log_error("OpenAI", str(e), f"Attempt {attempt + 1}")
                if attempt == max_retries - 1:
                    return "❌ Вибачте, сервіс тимчасово недоступний."
                time.sleep(1)

        return "❌ Помилка сервісу."


openai_client = OpenAIClient()