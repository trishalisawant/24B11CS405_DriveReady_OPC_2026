# Sweet Crumbs Home Bakery – LangChain AI Assistant

## AI Agents Workshop – Level 2 | Day 3

### Project Overview

This project develops an AI-powered assistant for **Sweet Crumbs Home Bakery** using Python, LangChain, and the Groq API.

The assistant can answer customer questions, remember previous conversations, use prompt templates, and perform automated testing to check the quality of its responses.

A basic LangChain agent is also created as an introduction to AI agents. Real tool integration will be implemented on Day 4.

### Objectives

- Understand the difference between a chatbot and an AI agent.
- Learn the four main parts of an AI agent.
- Understand the Think → Act → Observe → Repeat loop.
- Learn the three levels of AI.
- Understand why LangChain is useful.
- Build a LangChain model, prompt template, and chain.
- Implement conversation memory.
- Create automated tests using a CSV file.
- Build a basic LangChain agent.

### Technologies Used

- Python
- Google Colab
- LangChain
- LangChain-Groq
- Groq API
- CSV
- ChatGPT-compatible language model

### Bakery Menu

| Product | Price |
|---|---:|
| Plum Cake | ₹500 |
| Chocolate Cake | ₹650 |
| Cupcake | ₹80 |

### Features

**1. Groq API Integration**

Connects the application to the Groq API and loads the language model using LangChain.

**2. LangChain Chat Model**

Uses `ChatGroq` to communicate with the language model.

**3. Prompt Template**

Uses `ChatPromptTemplate` to create structured prompts for the bakery assistant.

**4. Conversation Memory**

Uses `MessagesPlaceholder` and Python history to remember previous customer messages during the current session.

**5. LangChain Chain**

Uses the LangChain pipe operator to connect the prompt, model, and output parser.

```python
chain = prompt | llm | StrOutputParser()
```

**6. Automated Testing**

Creates a `tests.csv` file containing customer questions and expected keywords.

**7. Test Pass Rate**

Runs all test cases and displays:
- Total tests
- Passed tests
- Failed tests
- Overall pass percentage

**8. Basic AI Agent**

Creates a basic LangChain agent using `create_agent`. No external tools are connected yet.

**9. Interactive Chatbot**

Allows customers to interact with the bakery assistant through the terminal-style input loop in Google Colab.

### Important Bakery Rules

- All products are baked to order.
- Orders require at least 24 hours' notice.
- All cakes have eggless versions.
- Plum cake costs ₹500.
- Chocolate cake costs ₹650.
- Cupcakes cost ₹80 each.
- Never promise a delivery time or location.
- If information is unavailable, respond: "I'll check with the owner."
- Keep responses under 50 words.

### Concepts Learned

| Concept | Description |
|---|---|
| Chatbot vs Agent | Answers questions vs taking actions |
| Brain | Language model |
| Instructions | System prompt |
| Tools | Functions an agent can use |
| Memory | Conversation history |
| Agent Loop | Think → Act → Observe → Repeat |
| Traditional AI | Follows fixed rules |
| Generative AI | Creates content |
| Agentic AI | Plans and takes actions |
| LangChain | Framework for building LLM applications |
| Prompt Template | Reusable prompt with variables |
| Chain | Connects multiple processing steps |
| Automated Testing | Checks AI responses against expected results |

### How to Run the Project

1. Open the notebook in Google Colab.
2. Install the required LangChain libraries.
3. Add `GROQ_API_KEY` to Google Colab Secrets.
4. Enable Notebook access for the secret.
5. Run the complete code.
6. Check the chatbot responses.
7. Generate the `tests.csv` file.
8. Run `run_tests()` to check the pass rate.
9. Run `start_chat()` to start the interactive chatbot.

### Sample Interaction

**Customer:** Hi, my name is Ravi.

**Assistant:** Hello Ravi! Welcome to Sweet Crumbs Home Bakery.

**Customer:** What is my name?

**Assistant:** Your name is Ravi!

**Customer:** What is the price of 6 cupcakes?

**Assistant:** 6 cupcakes cost ₹480.

### Project Structure

```text
Day-3/
│
├── task.py
├── README.md
└── tests.csv
```

### Testing

The project includes five initial test cases:

| Customer Question | Expected Keyword |
|---|---|
| How much is a plum cake? | 500 |
| Do you make eggless cakes? | eggless |
| Can I get a cake today evening? | 24 hours |
| Do you deliver to Kakinada? | check with the owner |
| What is the price of 6 cupcakes? | 480 |

The testing function checks whether the assistant's answer contains the expected keyword and calculates the overall pass rate.

### Future Improvements

- Add Python functions as agent tools.
- Connect Google Sheets to save customer orders.
- Add order availability checking.
- Implement automatic order confirmation.
- Add long-term customer memory.
- Improve testing with more customer questions.

### Learning Outcome

Successfully developed a LangChain-based bakery assistant with Groq API integration, prompt templates, conversation memory, chains, automated CSV testing, and a basic AI agent.

This project provides the foundation for building a tool-using AI agent in Day 4.

---

**AI Agents Workshop – Level 2 – Day 3 Completed**
