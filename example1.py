import os

from litellm import completion

api_key = os.getenv("AI_CREDIT_KEY")
base_url = os.getenv("AI_CREDIT_URL")

response = completion(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "system",
            "content": "You are an assistant that summarizes emails."
        },
        {
            "role": "user",
            "content": "Extract the sender's name and summarize "
                      "the key requests:\n\n" + "email_text"
        }
    ]
)

print(response)
print("----------------------------------------------")
print(response["choices"][0]["message"]["content"])