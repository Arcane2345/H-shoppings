# pages/1_Home.py
import streamlit as st
from datetime import datetime
from utils import init_session

init_session()

st.title("🛍️ Welcome to Hshoppings!")
st.markdown("🟢 **Members get a 5% discount on every purchase!**")

items = {
    "Orange": 6, "Apple": 8, "Grapes": 5, "Banana": 4,
    "Mango": 12, "Strawberries": 20, "Pineapple": 15,
    "Potato": 14, "Broccoli": 17, "Tomato": 10, "Carrot": 9,
    "Spinach": 6, "Cucumber": 7, "Onion": 8, "Garlic": 11,
    "Cauliflower": 13, "Lettuce": 7, "Bread": 6, "Donuts": 10,
    "Bagel": 5, "Milk": 9, "Cheese": 14, "Eggs": 7, "Butter": 12,
    "Rice": 10, "Pasta": 8, "Cereal": 11
}

search = st.text_input("🔍 Search for an item:")
filtered_items = {k: v for k, v in items.items() if search.lower() in k.lower()} if search else items

if not filtered_items:
    st.warning("No items match your search.")
    st.stop()

cart = {}
st.write("### 🛒 Select Quantity for Each Product")

with st.form("purchase_form"):
    for item, price in filtered_items.items():
        qty = st.number_input(f"{item} (${price}/unit)", min_value=0, step=1, key=item)
        if qty > 0:
            cart[item] = {"price": price, "qty": qty}

    buyer_name = st.text_input("Enter your name for the receipt")
    submit_btn = st.form_submit_button("Buy Now")

    if submit_btn:
        if not cart:
            st.warning("Please select at least one item.")
        elif buyer_name.strip() == "":
            st.warning("Please enter your name.")
        else:
            subtotal = sum(info["price"] * info["qty"] for info in cart.values())
            is_member = any(buyer_name.strip().lower() == m[0].lower() for m in st.session_state.members)
            discount = 0.05 * subtotal if is_member else 0
            total = subtotal - discount
            transaction = {
                "Buyer": buyer_name,
                "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Items": ", ".join([f"{item} ({info['qty']})" for item, info in cart.items()]),
                "Subtotal": round(subtotal, 2),
                "Discount": round(discount, 2),
                "Total": round(total, 2)
            }
            st.session_state.transactions.append(transaction)
            st.success("✅ Purchase successful!")
            st.write(f"**Subtotal:** ${subtotal:.2f}")
            st.write(f"**Discount:** ${discount:.2f}")
            st.write(f"**Total Paid:** ${total:.2f}")
