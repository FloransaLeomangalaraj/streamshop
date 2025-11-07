import streamlit as st
import os

# ---------- PAGE SETTINGS ----------
st.set_page_config(page_title="E-Commerce Store", page_icon="🛍️", layout="wide")

# ---------- HEADER ----------
st.title("🛍️ Welcome to StreamShop")
st.write("Your one-stop online store built using Streamlit!")

st.divider()

# ---------- SIDEBAR ----------
st.sidebar.header("Filter Products")
category = st.sidebar.selectbox("Choose a category", ["All", "Electronics", "Fashion", "Home Decor"])

price_range = st.sidebar.slider("Select Price Range", 100, 5000, (500, 3000))
st.sidebar.write(f"Showing items between ₹{price_range[0]} - ₹{price_range[1]}")

st.sidebar.write("Made with ❤️ using Streamlit")

# ---------- PRODUCT DATA ----------
products = [
    {
        "name": "Wireless Headphones",
        "price": 1299,
        "image": "images/OIP.jpeg",
        "category": "Electronics",
        "description": "High-quality sound with noise cancellation and long battery life."
    },
    {
        "name": "Smart Watch",
        "price": 2499,
        "image": "images/watch.jpg",
        "category": "Electronics",
        "description": "Track your fitness and notifications with this stylish smartwatch."
    },
    {
        "name": "Home Decor Lamp",
        "price": 1799,
        "image": "images/lamp.jpg",
        "category": "Home Decor",
        "description": "Elegant table lamp to brighten up your living space."
    }
]

# ---------- DISPLAY PRODUCTS ----------
cols = st.columns(2)

for i, product in enumerate(products):
    if (category == "All" or product["category"] == category) and price_range[0] <= product["price"] <= price_range[1]:
        col = cols[i % 2]
        with col:
            st.subheader(product["name"])

            # Handle image safely
            image_path = os.path.join(os.getcwd(), product["image"])
            if os.path.exists(image_path):
                st.image(image_path, use_container_width=True)
            else:
                st.warning(f"Image not found for {product['name']}")

            st.write(product["description"])
            st.metric(label="Price", value=f"₹{product['price']}")
            st.button(f"🛒 Add {product['name']} to Cart", key=product["name"])

st.divider()
st.write("© 2025 StreamShop - All Rights Reserved")
