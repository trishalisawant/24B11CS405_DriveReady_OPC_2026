# Sweet Crumbs Home Bakery – AI Chatbot with Memory

## AI Agents Workshop – Day 2

### Project Overview
This project builds an AI-powered chatbot for **Sweet Crumbs Home Bakery** using Python and the Groq API.

The chatbot can answer customer questions, remember previous messages, classify customer messages, extract order details in JSON format, and calculate product prices.

### Objectives
- Understand chatbot memory.
- Learn structured prompting.
- Classify customer messages using AI.
- Extract order details in JSON format.
- Work with Python dictionaries and functions.
- Understand decorators and exception handling.

### Technologies Used
- Python
- Google Colab
- Groq API
- OpenAI Python Library
- JSON

### Bakery Menu

| Product | Price |
|---|---:|
| Plum Cake | ₹500 |
| Chocolate Cake | ₹650 |
| Cupcake | ₹80 |

### Features

**1. Chatbot with Memory**

The chatbot remembers previous messages during the current session and can answer questions using that conversation history.

**2. Message Classification**

The AI classifies customer messages into three categories:
- Order
- Question
- Complaint

**3. Order Extraction**

The chatbot extracts customer order information in JSON format, including:
- Customer name
- Product name
- Quantity
- Required date
- Eggless preference

**4. Price Calculation**

Python functions calculate the total price based on the selected product and quantity.

**5. Decorators**

A Python decorator is used to log function calls and results.

**6. Error Handling**

Exception handling is used to manage API errors and invalid inputs.

### Important Bakery Rules
- All products are baked to order.
- Orders require at least 24 hours' notice.
- All cakes have eggless versions.
- Never promise a delivery time.
- If information is unavailable, respond: "I'll check with the owner."

### Concepts Learned
- Chatbot memory
- System prompts
- Few-shot prompting
- Message classification
- JSON extraction
- Python dictionaries
- Functions and type hints
- Decorators
- Try-except error handling
- API integration

### How to Run the Project

1. Open the Python notebook in Google Colab.
2. Install the required library.
3. Add your `GROQ_API_KEY` in Google Colab Secrets.
4. Enable Notebook access for the secret.
5. Run all code cells.
6. Execute `start_chat()` to start the interactive chatbot.

### Sample Interaction

**Customer:** Hi, my name is Ravi.

**Customer:** I need 2 chocolate cakes.

**Customer:** What is my name and what did I order?

**Chatbot:** Your name is Ravi, and you ordered 2 chocolate cakes.

### Project Structure

```text
Day-2/
│
├── task.py
└── README.md
```

### Future Improvements
- Connect the chatbot to Google Sheets.
- Store customer orders permanently.
- Add more bakery products.
- Build a web-based chatbot interface.

### Learning Outcome
Successfully developed a chatbot with conversation memory, message classification, JSON order extraction, price calculation, decorators, and error handling using Python and the Groq API.

---

**AI Agents Workshop – Day 2 Completed**
