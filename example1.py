from litellm import completion

email_text = """Subject: Password Reset & Email Verification Request - Alice Johnson

Hi Support Team,

I'm unable to access my account and would like to request a password reset. Before you send the reset link, could you also confirm that alice.johnson@example.com is the email address currently on file for my account?

Please let me know if you need any additional details from me to verify my identity and complete this request.

Thanks,
Alice Johnson"""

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
                      "the key requests:\n\n" + email_text
        }
    ]
)

print(response)
print("----------------------------------------------")
print(response["choices"][0]["message"]["content"])