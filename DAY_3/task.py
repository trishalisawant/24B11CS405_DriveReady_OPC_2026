
# ============================================================
# DAY 3 - SWEET CRUMBS HOME BAKERY AI ASSISTANT
# LangChain + Groq + Prompt Template + Memory + Testing
# ============================================================


# STEP 1: INSTALL REQUIRED LIBRARIES

%pip install -q -U langchain langchain-groq


# STEP 2: IMPORT LIBRARIES

import os
import csv

from google.colab import userdata

from langchain_groq import ChatGroq

from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)

from langchain_core.output_parsers import StrOutputParser

print("Libraries imported successfully!")


# STEP 3: CONNECT GROQ API

try:
    GROQ_API_KEY = userdata.get("GROQ_API_KEY")

    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is empty. Check Colab Secrets.")

    os.environ["GROQ_API_KEY"] = GROQ_API_KEY

    print("Groq API key loaded successfully!")

except Exception as e:
    raise RuntimeError(
        "Could not load GROQ_API_KEY. "
        "Add it in Colab Secrets and enable Notebook access."
    ) from e


# STEP 4: LOAD THE LANGUAGE MODEL

MODEL_NAME = "openai/gpt-oss-20b"

llm = ChatGroq(
    model=MODEL_NAME,
    temperature=0.3
)

print("Groq model loaded successfully!")
print("Model:", MODEL_NAME)


# STEP 5: CREATE THE SYSTEM PROMPT

SYSTEM = """
ROLE:
You are a friendly AI assistant for Sweet Crumbs Home Bakery.

FACTS:
1. Plum cake costs Rs 500.
2. Chocolate cake costs Rs 650.
3. One cupcake costs Rs 80.
4. All cakes have eggless versions.
5. Orders require at least 24 hours' notice.

RULES:
1. Be polite and friendly.
2. Reply in English or Telugu, matching the customer's language.
3. Keep every answer under 50 words.
4. Never promise a delivery time or delivery location.
5. If information is not available, say:
   "I'll check with the owner."
6. Calculate product totals carefully.
7. For same-day orders, clearly explain the 24-hour notice rule.
8. Do not invent prices or bakery policies.

FORMAT:
Give a short, clear and helpful answer.
"""


# STEP 6: CREATE THE CHAT PROMPT TEMPLATE

prompt = ChatPromptTemplate.from_messages([

    ("system", SYSTEM),

    MessagesPlaceholder(variable_name="history"),

    ("human", "{question}")

])

print("Chat prompt template created!")


# STEP 7: CREATE THE LANGCHAIN CHAIN

chain = prompt | llm | StrOutputParser()

print("LangChain chain created successfully!")


# STEP 8: CREATE CHAT MEMORY

history = []

MAX_MESSAGES = 16

print("Conversation memory created!")


# STEP 9: CREATE THE ASK FUNCTION

def ask(question: str) -> str:
    """
    Send a question to the bakery assistant.
    Store the conversation in memory.
    Return the assistant's answer.
    """

    global history

    answer = chain.invoke({
        "history": history,
        "question": question
    })

    # Save customer question and AI answer
    history.append(("human", question))
    history.append(("ai", answer))

    # Keep only the latest messages
    history = history[-MAX_MESSAGES:]

    return answer


# STEP 10: TEST THE CHATBOT

print("\n========== CHATBOT TEST ==========")

print("\nCustomer: Hi, I'm Ravi. Do you make eggless cakes?")
print("Assistant:", ask("Hi, I'm Ravi. Do you make eggless cakes?"))

print("\nCustomer: What is my name?")
print("Assistant:", ask("What is my name?"))

print("\nCustomer: How much is a plum cake?")
print("Assistant:", ask("How much is a plum cake?"))

print("\nCustomer: Can I get a cake today evening?")
print("Assistant:", ask("Can I get a cake today evening?"))


# STEP 11: CREATE THE TEST FILE

test_cases = [
    {
        "question": "How much is a plum cake?",
        "must_include": "500"
    },
    {
        "question": "Do you make eggless cakes?",
        "must_include": "eggless"
    },
    {
        "question": "Can I get a cake today evening?",
        "must_include": "24 hours"
    },
    {
        "question": "Do you deliver to Kakinada?",
        "must_include": "check with the owner"
    },
    {
        "question": "What is the price of 6 cupcakes?",
        "must_include": "480"
    }
]

with open("tests.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["question", "must_include"]
    )

    writer.writeheader()
    writer.writerows(test_cases)

print("\ntests.csv created successfully!")


# STEP 12: CREATE THE AUTOMATIC TESTING FUNCTION

def run_tests(path: str = "tests.csv") -> None:
    """
    Read questions from tests.csv.
    Check whether each answer contains the expected text.
    Print PASS or FAIL and calculate the pass rate.
    """

    passed = 0
    failed = 0

    with open(path, "r", encoding="utf-8") as file:

        rows = list(csv.DictReader(file))

    print("\n========== AUTOMATED TESTING ==========\n")

    for index, row in enumerate(rows, start=1):

        question = row["question"]
        expected = row["must_include"]

        try:

            # Use an empty history for independent tests
            answer = chain.invoke({
                "history": [],
                "question": question
            })

            # Check expected text
            if expected.lower() in answer.lower():

                print(f"TEST {index}: PASS")
                passed += 1

            else:

                print(f"TEST {index}: FAIL")
                failed += 1

            print("Question:", question)
            print("Expected:", expected)
            print("Answer:", answer)
            print("-" * 60)

        except Exception as e:

            print(f"TEST {index}: ERROR")
            print("Error:", str(e))
            failed += 1

    total = len(rows)

    if total > 0:
        pass_rate = (passed / total) * 100
    else:
        pass_rate = 0

    print("\n========== TEST SUMMARY ==========")
    print("Total tests:", total)
    print("Passed:", passed)
    print("Failed:", failed)
    print(f"Pass rate: {pass_rate:.0f}%")


# STEP 13: RUN ALL TESTS

run_tests()


# STEP 14: CREATE A BASIC LANGCHAIN AGENT
# This agent has no tools yet.
# Real tools will be added in Day 4.

from langchain.agents import create_agent

agent = create_agent(
    model=llm,
    tools=[],
    system_prompt=SYSTEM
)

print("\nBasic LangChain agent created!")


# STEP 15: TEST THE BASIC AGENT

agent_result = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "Do you make eggless cakes?"
        }
    ]
})

agent_answer = agent_result["messages"][-1].content

print("\n========== BASIC AGENT TEST ==========")
print("Customer: Do you make eggless cakes?")
print("Agent:", agent_answer)


# STEP 16: CREATE INTERACTIVE CHAT

def start_chat():

    """
    Start an interactive bakery chatbot.
    Type 'exit' to stop the conversation.
    """

    print("\n======================================")
    print("WELCOME TO SWEET CRUMBS HOME BAKERY")
    print("Type 'exit' to stop the chatbot.")
    print("======================================")

    while True:

        user_input = input("\nCustomer: ").strip()

        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Assistant: Thank you for visiting Sweet Crumbs!")
            break

        if not user_input:
            print("Please enter a message.")
            continue

        try:

            response = ask(user_input)

            print("\nAssistant:", response)

        except Exception as e:

            print("Sorry, something went wrong:", str(e))


# STEP 17: DAY 3 COMPLETION MESSAGE

print("\n======================================")
print("DAY 3 TASK EXECUTION COMPLETED!")
print("======================================")

print("Groq API: Connected")
print("LangChain Model: Loaded")
print("Prompt Template: Created")
print("Conversation Memory: Created")
print("LangChain Chain: Created")
print("CSV Test File: Created")
print("Automated Testing: Executed")
print("Basic Agent: Created")
print("\nRun start_chat() to chat with your bakery assistant.")
