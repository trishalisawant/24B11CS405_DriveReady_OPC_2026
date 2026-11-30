# =====================================================
# DAY 1 - SWEET CRUMBS HOME BAKERY
# AI AGENTS WORKSHOP - LEVEL 1
# =====================================================


# STEP 1: INSTALL REQUIRED LIBRARY

!pip install -q openai


# STEP 2: IMPORT LIBRARIES

from google.colab import userdata
from openai import OpenAI


# STEP 3: CONNECT TO GROQ API

GROQ_API_KEY = userdata.get("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY not found. "
        "Please add it in Google Colab Secrets."
    )

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

print("Groq API connected successfully!")


# STEP 4: SELECT THE MODEL

MODEL = "openai/gpt-oss-20b"

print("Model:", MODEL)


# STEP 5: CREATE THE BAKERY SYSTEM PROMPT

SYSTEM = """
ROLE:
You are a friendly AI assistant for Sweet Crumbs Home Bakery.

ABOUT THE BAKERY:
Sweet Crumbs is a home bakery that prepares fresh cakes
and cupcakes for customers.

FACTS:
1. All products are baked to order.
2. Orders require at least 24 hours' notice.
3. All cakes have eggless versions available.
4. Plum cake costs Rs 500.
5. Chocolate cake costs Rs 650.
6. Cupcakes cost Rs 80 each.

RULES:
1. Never promise a delivery time.
2. Never invent prices or bakery information.
3. If information is not available, say:
   "I'll check with the owner."
4. Always be polite and friendly.
5. Keep answers under 50 words.
6. Reply in English or Telugu according to the
   customer's language.
"""


# STEP 6: CREATE THE CHATBOT FUNCTION

def bakery_chatbot(question):

    response = client.chat.completions.create(

        model=MODEL,

        temperature=0.2,

        messages=[
            {
                "role": "system",
                "content": SYSTEM
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    answer = response.choices[0].message.content

    print("\nCustomer Question:")
    print(question)

    print("\nBakery Chatbot Answer:")
    print(answer)

    print("\nToken Usage:")
    print("Input tokens:", response.usage.prompt_tokens)
    print("Output tokens:", response.usage.completion_tokens)
    print("Total tokens:", response.usage.total_tokens)

    return answer


# STEP 7: TEST THE BAKERY CHATBOT

print("\n===================================")
print("   SWEET CRUMBS HOME BAKERY")
print("===================================")

bakery_chatbot(
    "Can I get an eggless cake today evening?"
)


# STEP 8: TEST DIFFERENT CUSTOMER QUESTIONS

questions = [

    "What is the price of a chocolate cake?",

    "Do you have eggless cakes?",

    "What is the price of a plum cake?",

    "How much does one cupcake cost?",

    "Can I order a cake for tomorrow?",

    "Do you provide same-day delivery to Kakinada?",

    "What is the price of a vanilla cake?",

    "నాకు చాక్లెట్ కేక్ కావాలి. దాని ధర ఎంత?"
]

for i, question in enumerate(questions, start=1):

    print("\n===================================")
    print("CUSTOMER TEST", i)
    print("===================================")

    bakery_chatbot(question)


print("\n===================================")
print("DAY 1 TASK COMPLETED SUCCESSFULLY!")
print("===================================")
