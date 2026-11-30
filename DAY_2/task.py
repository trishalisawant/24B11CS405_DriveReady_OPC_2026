
# ============================================================
# SWEET CRUMBS HOME BAKERY
# AI AGENTS WORKSHOP - LEVEL 1 - DAY 2
# Prompts, Memory and Python for AI Agents
# ============================================================


# STEP 1: INSTALL LIBRARY

!pip install -q openai


# STEP 2: IMPORT LIBRARIES

import json
import functools
import re

from google.colab import userdata
from openai import (
    OpenAI,
    RateLimitError,
    AuthenticationError,
    APIConnectionError,
    APITimeoutError
)


# STEP 3: CONNECT TO GROQ API

try:
    GROQ_API_KEY = userdata.get("GROQ_API_KEY")

    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is empty.")

    client = OpenAI(
        api_key=GROQ_API_KEY,
        base_url="https://api.groq.com/openai/v1",
        timeout=60.0,
        max_retries=2
    )

    print("Groq API connected successfully!")

except Exception as e:
    raise RuntimeError(
        "Could not connect to Groq. Check your "
        "Colab Secrets and Notebook access."
    ) from e


# STEP 4: SELECT MODEL

MODEL = "openai/gpt-oss-20b"

print("Model:", MODEL)


# STEP 5: CREATE THE BAKERY MENU (PYTHON DICT)

MENU = {
    "plum cake": 500,
    "chocolate cake": 650,
    "cupcake": 80
}

print("\nBakery Menu:")
print(json.dumps(MENU, indent=4))


# STEP 6: CREATE SYSTEM PROMPT
# Four parts: ROLE, FACTS, RULES, FORMAT

SYSTEM = f"""
ROLE:
You are a friendly AI assistant for Sweet Crumbs Home Bakery.

FACTS:
Our bakery menu and prices are:
{json.dumps(MENU)}

All products are baked to order.
Orders require at least 24 hours' notice.
All cakes have eggless versions.
We do not have confirmed delivery-time information.

RULES:
1. Never invent product prices.
2. Never promise a delivery time.
3. Never invent bakery policies.
4. If information is unavailable, say:
   "I'll check with the owner."
5. Remember the customer's name and order using
   the conversation history.
6. Do not claim an order is booked or paid for.

FORMAT:
Keep answers under 50 words.
Be polite and friendly.
Reply in English or Telugu according
to the customer's language.
"""


# STEP 7: FEW-SHOT PROMPTING
# Examples teach the model how to classify messages.

CLASSIFIER_SYSTEM = """
Classify each bakery customer message into exactly
one of these categories:

order
question
complaint

Return only the category in lowercase.
Do not provide explanations.
"""

FEW_SHOT_MESSAGES = [
    {
        "role": "system",
        "content": CLASSIFIER_SYSTEM
    },

    {
        "role": "user",
        "content": "I need two plum cakes for Friday."
    },
    {
        "role": "assistant",
        "content": "order"
    },

    {
        "role": "user",
        "content": "Do you have eggless cakes?"
    },
    {
        "role": "assistant",
        "content": "question"
    },

    {
        "role": "user",
        "content": "The cake I received was dry."
    },
    {
        "role": "assistant",
        "content": "complaint"
    }
]


def classify_message(message: str) -> str:
    """Classify a bakery customer message."""

    messages = FEW_SHOT_MESSAGES + [
        {
            "role": "user",
            "content": message
        }
    ]

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0
    )

    result = response.choices[0].message.content

    result = result.strip().lower()

    if result not in ("order", "question", "complaint"):
        return "unknown"

    return result


# STEP 8: JSON ORDER EXTRACTION

ORDER_SYSTEM = """
Extract bakery order details from the customer's message.

Return ONLY valid JSON with these keys:

{
    "name": "string or null",
    "item": "string or null",
    "qty": "integer or null",
    "date": "string or null",
    "eggless": "boolean or null"
}

Rules:
1. Never invent missing information.
2. Use null when a field is unknown.
3. qty must be an integer.
4. eggless must be true, false or null.
5. Do not add explanations outside JSON.
"""


def extract_order(message: str) -> dict:
    """Extract structured order information from a message."""

    response = client.chat.completions.create(
        model=MODEL,
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": ORDER_SYSTEM
            },
            {
                "role": "user",
                "content": message
            }
        ]
    )

    reply = response.choices[0].message.content

    try:
        # Remove optional Markdown code fences
        cleaned = re.sub(
            r"^```(?:json)?\s*|\s*```$",
            "",
            reply.strip(),
            flags=re.IGNORECASE
        )

        order = json.loads(cleaned)

        if not isinstance(order, dict):
            raise ValueError("Expected a JSON object.")

        required_keys = [
            "name", "item", "qty", "date", "eggless"
        ]

        for key in required_keys:
            if key not in order:
                raise ValueError(f"Missing field: {key}")

        return order

    except (json.JSONDecodeError, ValueError) as e:
        print("JSON extraction error:", e)
        return {
            "name": None,
            "item": None,
            "qty": None,
            "date": None,
            "eggless": None
        }


# STEP 9: DICTIONARY AND PRICE CALCULATION

def normalise_item(item: str) -> str:
    """Clean an item name before menu lookup."""

    return item.lower().strip()


def get_price(item: str, qty: int = 1) -> int:
    """
    Return the total price in rupees
    for the requested quantity.
    """

    item = normalise_item(item)

    if item not in MENU:
        raise KeyError(f"{item} is not available on the menu.")

    if not isinstance(qty, int) or isinstance(qty, bool) or qty < 1:
        raise ValueError("Quantity must be a positive integer.")

    return MENU[item] * qty


# STEP 10: DECORATOR FOR FUNCTION LOGGING

def log_call(func):
    """Add logging before and after a function call."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):

        print(f"[LOG] Calling {func.__name__}")

        result = func(*args, **kwargs)

        print(f"[LOG] Result: {result}")

        return result

    return wrapper


# Apply decorator to the price function

get_price = log_call(get_price)


# STEP 11: CREATE CHAT MEMORY

history = [
    {
        "role": "system",
        "content": SYSTEM
    }
]

MAX_TURNS = 8


# STEP 12: CREATE CHAT FUNCTION WITH MEMORY

def chat(user_text: str) -> str:
    """
    Send customer messages to the model
    and maintain conversation history.
    """

    history.append({
        "role": "user",
        "content": user_text
    })

    # Keep system message and last 8 complete turns
    recent_history = (
        [history[0]]
        + history[1:][-MAX_TURNS * 2:]
    )

    try:

        response = client.chat.completions.create(
            model=MODEL,
            messages=recent_history,
            temperature=0.3
        )

        reply = response.choices[0].message.content

        if not reply:
            reply = "Sorry, I could not generate a response."

        # Save assistant response in memory
        history.append({
            "role": "assistant",
            "content": reply
        })

        return reply

    except RateLimitError:
        history.pop()
        return "We're a little busy. Please try again in a minute."

    except AuthenticationError:
        history.pop()
        return "There is an API authentication problem. Please contact the owner."

    except (APIConnectionError, APITimeoutError):
        history.pop()
        return "I cannot reach the server right now. Please try again shortly."

    except Exception as e:
        history.pop()
        print("Technical error:", str(e))
        return "Sorry, something went wrong. Please try again."


# STEP 13: TEST PRICE CALCULATION

print("\n========== PRICE TEST ==========")

try:
    total = get_price("cupcake", 6)
    print("Total price: Rs", total)

    total = get_price("plum cake", 2)
    print("Two plum cakes: Rs", total)

except (KeyError, ValueError) as e:
    print("Price error:", e)


# STEP 14: TEST FEW-SHOT CLASSIFICATION

print("\n========== MESSAGE CLASSIFICATION ==========")

test_messages = [
    "I want two chocolate cakes.",
    "Do you have eggless cakes?",
    "My cake was damaged."
]

for message in test_messages:

    try:
        category = classify_message(message)

        print("\nMessage:", message)
        print("Category:", category)

    except Exception as e:
        print("Classification error:", e)


# STEP 15: TEST JSON ORDER EXTRACTION

print("\n========== JSON ORDER EXTRACTION ==========")

customer_message = (
    "Hi, I am Ravi. I need 2 plum cakes "
    "for 24th December, eggless please."
)

try:

    order = extract_order(customer_message)

    print(json.dumps(order, indent=4))

except Exception as e:
    print("Order extraction failed:", e)


# STEP 16: TEST CHAT MEMORY

print("\n========== CHAT MEMORY TEST ==========")

print("Customer:", "Hi, my name is Ravi.")
print("Bot:", chat("Hi, my name is Ravi."))

print("\nCustomer:", "I need 2 chocolate cakes.")
print("Bot:", chat("I need 2 chocolate cakes."))

print("\nCustomer:", "What is my name and what did I order?")
print("Bot:", chat("What is my name and what did I order?"))


# STEP 17: INTERACTIVE CHATBOT

def start_chat():
    """Start the Sweet Crumbs customer chat."""

    print("\n======================================")
    print(" WELCOME TO SWEET CRUMBS HOME BAKERY")
    print(" Type 'bye' to end the conversation.")
    print("======================================")

    while True:

        user_text = input("\nYou: ").strip()

        if user_text.lower() in ("bye", "exit", "quit"):
            print("Bot: Thank you for visiting Sweet Crumbs!")
            break

        if not user_text:
            print("Bot: Please enter a message.")
            continue

        print("Bot:", chat(user_text))


# STEP 18: COMPLETION MESSAGE

print("\n======================================")
print("DAY 2 TASK EXECUTION COMPLETED!")
print("======================================")

# Run this separately when you want to chat:
# start_chat()
