# Minimal sketch of an agent loop
from litellm import completion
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
        "content": ("You are an agent that can retrieve past emails, "
                    "call tools, and summarize.")
    },
    {
        "role": "user",
        "content": f"Summarize this new email:\n\n{email_text}"
    }
]

for step in range(10):  # cap the number of steps
    resp = completion(model="gpt-4o-mini", messages=messages, tools=tools)
    msg = resp["choices"][0]["message"]

    # If the model requests a tool, run it and append the result
    if "tool_calls" in msg:
        messages.append(msg)  # append the assistant turn with tool_calls
        # (execute retrieval or tool functions here)
        messages.append({
            "role": "tool",
            "tool_call_id": msg["tool_calls"][0]["id"],
            "content": "Tool result goes here"
        })
        continue

    # If the model produces a final answer, stop
    if msg.get("content"):
        print("Final output:", msg["content"])
        break