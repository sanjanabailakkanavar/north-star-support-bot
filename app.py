import streamlit as st
from intent_classifier import classify_intent

st.set_page_config(
    page_title="North Star Support Bot",
    page_icon="🏕️"
)

# ==========================================
# Session State
# ==========================================
if "messages" not in st.session_state:
    st.session_state.messages = []

if "mode" not in st.session_state:
    st.session_state.mode = None

if "recommend_product" not in st.session_state:
    st.session_state.recommend_product = None


# ==========================================
# Helper Functions
# ==========================================
def add_message(role, content):
    st.session_state.messages.append(
        {
            "role": role,
            "content": content
        }
    )


def main_menu():
    return """
Can I help you with anything else?

1. Order Tracking
2. Returns & Exchanges
3. Product Recommendations
4. Shipping Information
5. Live Agent Support
"""


# ==========================================
# Welcome Message
# ==========================================
if len(st.session_state.messages) == 0:

    add_message(
        "assistant",
        """
🏕️ **Welcome to North Star Support Bot!**

I'm here to help with:

1. Order Tracking
2. Returns & Exchanges
3. Product Recommendations
4. Shipping Information
5. Live Agent Support

How can I assist you today?
"""
    )


# ==========================================
# Display Chat History
# ==========================================
for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


# ==========================================
# User Input
# ==========================================
user_input = st.chat_input(
    "Type your message..."
)

if user_input:

    add_message("user", user_input)

    text = user_input.strip().lower()

    response = ""

    # ======================================
    # ORDER TRACKING FLOW
    # ======================================
    if st.session_state.mode == "order_tracking":

        if text == "111":

            response = f"""
📦 **Order #111**

Status: Shipped

Expected Arrival: Tomorrow

{main_menu()}
"""

            st.session_state.mode = None

        elif text == "222":

            response = f"""
📦 **Order #222**

Status: Processing

Ships within 24 hours.

{main_menu()}
"""

            st.session_state.mode = None

        elif text == "333":

            response = """
📦 **Order #333**

Status: Delivered

Did you receive your package successfully?

Reply:

1. Yes
2. No
"""

            st.session_state.mode = "delivered_followup"

        else:

            response = """
❌ Invalid order number.

Valid order numbers:

1. 111
2. 222
3. 333

Please try again.
"""

    # ======================================
    # DELIVERED FOLLOWUP
    # ======================================
    elif st.session_state.mode == "delivered_followup":

        if "yes" in text:

            response = f"""
😊 Glad your package arrived successfully!

{main_menu()}
"""

            st.session_state.mode = None

        elif "no" in text:

            response = f"""
👤 Connecting you to a Live Agent...

A support representative will assist you shortly.

{main_menu()}
"""

            st.session_state.mode = None

        else:

            response = """
Please reply with:

1. Yes
2. No
"""

    # ======================================
    # PRODUCT QUESTION 1
    # ======================================
    elif st.session_state.mode == "recommend_product":

        st.session_state.recommend_product = text

        response = """
What conditions will you use it in?

Options:

• Cold Weather
• Rain
• Multi-Day Camping
"""

        st.session_state.mode = "recommend_condition"

    # ======================================
    # PRODUCT QUESTION 2
    # ======================================
    elif st.session_state.mode == "recommend_condition":

        product = st.session_state.recommend_product
        condition = text

        if "tent" in product and "cold" in condition:

            recommendation = """
🏕️ Four-Season Tent Category

Designed for colder weather and year-round adventures.
"""

        elif "jacket" in product and "rain" in condition:

            recommendation = """
🧥 Waterproof Rain Jacket Category

Ideal for wet weather conditions.
"""

        elif "backpack" in product:

            recommendation = """
🎒 Hiking Backpack Category

Suitable for hiking and multi-day camping.
"""

        else:

            recommendation = """
🏕️ Outdoor Camping Gear Category
"""

        response = f"""
Based on your needs, I recommend:

{recommendation}

{main_menu()}
"""

        st.session_state.mode = None

    # ======================================
    # INTENT CLASSIFICATION
    # ======================================
    else:

        intent = classify_intent(text)

        # -------------------
        # Order Tracking
        # -------------------
        if intent == "order_tracking":

            response = """
I'd be happy to help track your order.

Please enter your order number:

1. 111

2. 222

3. 333
"""

            st.session_state.mode = "order_tracking"

        # -------------------
        # Returns
        # -------------------
        elif intent == "returns":

            response = f"""
🔄 **Returns & Exchanges**

### Return Policy

• Returns accepted within 30 days

• Item must be unused

• Original packaging required

### Returns Link

https://www.northstar.com/returns

{main_menu()}
"""

        # -------------------
        # Product Recommendation
        # -------------------
        elif intent == "product_recommendation":

            response = """
I'd love to help!

What type of product are you looking for?

Options:

• Tent
• Jacket
• Backpack
"""

            st.session_state.mode = "recommend_product"

        # -------------------
        # Shipping
        # -------------------
        elif intent == "shipping":

            response = f"""
🚚 **Shipping Information**

• Standard Shipping: 3–5 business days

• Expedited Shipping: 1–2 business days

{main_menu()}
"""

        # -------------------
        # Human Handoff
        # -------------------
        elif intent == "human_handoff":

            response = f"""
👤 Connecting you to a Live Agent...

A support representative will assist you shortly.

{main_menu()}
"""

        # -------------------
        # Fallback
        # -------------------
        else:

            response = """
Sorry, I didn't understand that.

I can help with:

1. Order Tracking
2. Returns & Exchanges
3. Product Recommendations
4. Shipping Information
5. Live Agent Support

Please choose one of these options.
"""

    add_message(
        "assistant",
        response
    )

    st.rerun()