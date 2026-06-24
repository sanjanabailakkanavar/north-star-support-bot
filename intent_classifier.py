from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

VALID_INTENTS = [
    "order_tracking",
    "returns",
    "product_recommendation",
    "shipping",
    "human_handoff",
    "fallback"
]

def classify_intent(user_text):

    prompt = f"""
    Classify the user message into ONE intent.

    Possible intents:

    - order_tracking
    - returns
    - product_recommendation
    - shipping
    - human_handoff
    - fallback

    Rules:

    - Random numbers only => fallback
    - Gibberish => fallback
    - Unknown text => fallback
    - Product shopping questions => product_recommendation
    - Order status questions => order_tracking
    - Refund/Return/Exchange => returns
    - Delivery/Shipping questions => shipping
    - Human support requests => human_handoff

    Return ONLY the intent name.

    User Message:
    {user_text}
    """

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0
        )

        intent = (
            response.choices[0]
            .message.content
            .strip()
            .lower()
        )

        if intent not in VALID_INTENTS:
            return "fallback"

        return intent

    except:
        return "fallback"