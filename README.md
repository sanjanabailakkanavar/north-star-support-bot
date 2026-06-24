# 🏕️ North Star Support Bot

A customer support chatbot built for a simulated e-commerce company specializing in outdoor apparel and camping gear.

The chatbot uses **Groq LLM (Llama 3.1 8B Instant)** for intent classification and rule-based business logic to provide accurate and consistent responses.

---

## Features

### 📦 Order Tracking

Supports order status lookup using predefined order numbers:

| Order Number | Status |
|-------------|---------|
| 111 | Shipped, arriving tomorrow |
| 222 | Processing, ships within 24 hours |
| 333 | Delivered |

For delivered orders, the chatbot asks a follow-up question to verify successful delivery.

---

### 🔄 Returns & Exchanges

Provides return policy information:

- Returns accepted within 30 days
- Item must be unused
- Original packaging required

Returns Portal:

https://www.northstar.com/returns

---

### 🏕️ Product Recommendations

The chatbot asks:

1. Product type
2. Usage conditions

Then recommends a suitable category.

Examples:

| Product | Condition | Recommendation |
|----------|-----------|---------------|
| Tent | Cold Weather | Four-Season Tent |
| Jacket | Rain | Waterproof Rain Jacket |
| Backpack | Multi-Day Camping | Hiking Backpack |

---

### 🚚 Shipping Information

Provides shipping details:

- Standard Shipping: 3–5 business days
- Expedited Shipping: 1–2 business days

---

### 👤 Human Handoff

Users can request:

- Human support
- Representative
- Live agent
- Real person

The chatbot transitions to a live-agent handoff response.

---

### 🤖 Groq Intent Classification

The chatbot uses:

- Groq API
- Llama 3.1 8B Instant

for intent recognition.

Supported intents:

- order_tracking
- returns
- product_recommendation
- shipping
- human_handoff
- fallback

This enables understanding of natural language variations such as:

- "Where is my order?"
- "Track my package"
- "Where is my ordet?"
- "Can I send this back?"
- "How long is delivery?"

---

## Tech Stack

- Python
- Streamlit
- Groq API
- Llama 3.1 8B Instant
- Python Dotenv

---

## Project Structure

```text
northstar_chatbot/
│
├── app.py
├── intent_classifier.py
├── requirements.txt
├── .env
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd northstar_chatbot
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

---

## Run Application

```bash
streamlit run app.py
```

The application will launch in your browser.

---

## Sample Test Cases

### Order Tracking

```text
Where is my order?
111
```

### Returns

```text
I want to return my jacket
```

### Product Recommendation

```text
Need camping gear
Tent
Cold Weather
```

### Shipping

```text
How long is delivery?
```

### Human Handoff

```text
I want a human representative
```

### Fallback

```text
Banana spaceship pizza
```

---

## Architecture

```text
User
  ↓
Groq Intent Classifier
(Llama 3.1 8B Instant)
  ↓
Intent
  ↓
Business Logic
  ↓
Response
```

The LLM is used only for intent classification while business rules remain deterministic to ensure accurate handling of order tracking, returns, recommendations, shipping, and support workflows.

---

## Assignment Requirements Covered

✅ Order Tracking

✅ Returns & Exchanges

✅ Product Recommendations

✅ Shipping Information

✅ Human Handoff

✅ Intent Recognition

✅ Fallback Handling

✅ Conversation Flow

✅ Mock Data Handling

✅ Groq LLM Integration

---

## Author

**Sanjana Bailakkanavar**
AI/ML Engineer