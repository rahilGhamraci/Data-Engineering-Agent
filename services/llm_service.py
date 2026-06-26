from groq import Groq


class LLMService:

    def __init__(self, api_key):
        self.client = Groq(api_key=api_key)

    def invoke(self, prompt):

        try:

            response = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            return response.choices[0].message.content

        except TimeoutError:
            raise RuntimeError(
                "The request timed out while calling the LLM."
            )

        except ConnectionError:
            raise RuntimeError(
                "Unable to connect to the LLM service."
            )

        except Exception as e:
            raise RuntimeError(
                f"Unexpected LLM error: {str(e)}"
            )