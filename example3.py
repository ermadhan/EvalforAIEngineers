# Small archive of past support emails
email_text = """Subject: Password Reset & Email Verification Request - Alice Johnson

Hi Support Team,

I'm unable to access my account and would like to request a password reset. Before you send the reset link, could you also confirm that alice.johnson@example.com is the email address currently on file for my account?

Please let me know if you need any additional details from me to verify my identity and complete this request.

Thanks,
Alice Johnson"""

past_emails = [
    "Ticket #4521: Please reset my password. I cannot log in.",
    "Ticket #4605: Could you verify my email address on file?",
    "Ticket #4710: I need help updating my phone number."
]

# Embedding-based retrieval
from litellm import embedding, completion
import numpy as np

# Cosine similarity scores two embedding vectors from -1 (opposite)
# to 1 (identical). Higher means the two pieces of text are closer
# in meaning.
def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

corpus_response = embedding(
    model="text-embedding-3-small",
    input=past_emails
)
corpus_embeddings = [item["embedding"] for item in corpus_response["data"]]

query_response = embedding(
    model="text-embedding-3-small",
    input=email_text
)
query_embedding = query_response["data"][0]["embedding"]
scores = [cosine_similarity(query_embedding, e) for e in corpus_embeddings]
retrieved = past_emails[int(np.argmax(scores))]

# Combine retrieved context with the new email
messages = [
    {
        "role": "system",
        "content": "You are an assistant that summarizes emails with "
                    "context."
    },
    {
        "role": "user",
        "content": (f"Email:\n{email_text}\n\n"
                    f"Related past email:\n{retrieved}")
    }
]

response = completion(model="gpt-4o-mini", messages=messages)
print(response["choices"][0]["message"]["content"])
# Example output:
# "Sender: Alice Johnson.
#  Key requests: reset her account password and confirm contact information.
#  Context: this continues a previous unresolved login issue."