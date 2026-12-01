from litellm import completion
import json
import phonenumbers

email_text = """Subject: Password Reset & Email Verification Request - Alice Johnson

Hi Support Team,

I'm unable to access my account and would like to request a password reset. Before you send the reset link, could you also confirm that alice.johnson@example.com is the email address currently on file for my account?

Please let me know if you need any additional details from me to verify my identity and complete this request.

Call me at (415) 555-9021 ext. 7

Thanks,
Alice Johnson"""

# Define the tool as a Python function
def normalize_phone(number: str):
    print(f"Normalizing phone number: {number}")
    parsed = phonenumbers.parse(number, "US")
    return phonenumbers.format_number(
        parsed, phonenumbers.PhoneNumberFormat.E164
    )

# Tell the model what the tool is and how to call it
tools = [
    {
        "type": "function",
        "function": {
            "name": "normalize_phone",
            "description": "Convert a phone number to "
                           "standardized E.164 format",
            "parameters": {
                "type": "object",
                "properties": {"number": {"type": "string"}},
                "required": ["number"]
            }
        }
    }
]

messages = [
    {
        "role": "system",
        "content": (
            "You summarize emails. If the email contains a phone number, "
            "call normalize_phone with that number before you write the "
            "summary, and include the E.164 result in the summary."
        )
    },
    {"role": "user", "content": f"Summarize this email:\n\n{email_text}"}
]

resp = completion(model="gpt-4o-mini", messages=messages, tools=tools)
msg = resp["choices"][0]["message"]
print(msg)

# If the model calls the tool, run it and send back the result
if msg.get("tool_calls"):
    # First, append the assistant's own message (which carries the tool_calls)
    messages.append(msg)
    for call in msg["tool_calls"]:
        if call["function"]["name"] == "normalize_phone":
            args = json.loads(call["function"]["arguments"])
            result = normalize_phone(**args)
            messages.append({
                "role": "tool",
                "tool_call_id": call["id"],
                "name": "normalize_phone",
                "content": json.dumps(result)
            })

# Continue the conversation until the model produces a final summary
resp2 = completion(model="gpt-4o-mini", messages=messages, tools=tools)
#print(resp2)
print(resp2["choices"][0]["message"]["content"])