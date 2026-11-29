from litellm import completion

email_text = """Subject: Password Reset & Email Verification Request - Alice Johnson

Hi Support Team,

I'm unable to access my account and would like to request a password reset. Before you send the reset link, could you also confirm that alice.johnson@example.com is the email address currently on file for my account?

Please let me know if you need any additional details from me to verify my identity and complete this request.

Thanks,
Alice Johnson"""

messages = [
    {
        "role": "system",
        "content": ("You are an assistant that summarizes and "
                    "answers questions about emails.")
    },
    {"role": "user", "content": "Summarize this email:\n\n" + email_text}
]

response1 = completion(model="gpt-4o-2024-08-06", messages=messages)
print(response1["choices"][0]["message"]["content"])
# "Sender: Alice Johnson. Key requests: reset her account password;
#  verify email on file."

# Add the model's reply to the conversation and continue
messages.append({
    "role": "assistant",
    "content": response1["choices"][0]["message"]["content"]
})
messages.append({
    "role": "user",
    "content": "Does she mention her preferred contact method?"
})

response2 = completion(model="gpt-4o-2024-08-06", messages=messages)
print(response2["choices"][0]["message"]["content"])
# "Yes. She asks to be contacted by phone."