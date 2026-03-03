import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

st.title("🛍 Product Recommendation App")

# -------------------------------
# Fetch Categories from Backend
# -------------------------------
try:
    response = requests.get(f"{BASE_URL}/products")
    all_products = response.json()
    categories = sorted(list(set([p["category"] for p in all_products])))
except:
    categories = []

# -------------------------------
# Product Search Section
# -------------------------------
st.header("🔍 Search Products")

selected_category = st.selectbox(
    "Select Category",
    options=["All"] + categories
)

min_price = st.slider("Min Price", 0, 2000, 0)
max_price = st.slider("Max Price", 0, 2000, 1000)
min_rating = st.slider("Min Rating", 0.0, 5.0, 0.0, step=0.1)

if st.button("Search Products"):
    params = {}

    if selected_category != "All":
        params["category"] = selected_category

    if min_price > 0:
        params["min_price"] = min_price

    if max_price > 0:
        params["max_price"] = max_price

    if min_rating > 0:
        params["min_rating"] = min_rating

    response = requests.get(f"{BASE_URL}/products", params=params)

    if response.status_code == 200:
        products = response.json()
        if products:
            st.success(f"{len(products)} products found")
            st.dataframe(products)
        else:
            st.warning("No products found")

# -------------------------------
# Recommendation Section
# -------------------------------
st.header("⭐ Get Recommendations")

rec_category = st.selectbox(
    "Select Category for Recommendation",
    options=categories
)

budget = st.slider("Budget", 0, 2000, 500)
top_n = st.slider("Top N Products", 1, 10, 5)

if st.button("Get Recommendations"):
    data = {
        "category": rec_category,
        "budget": budget,
        "top_n": top_n
    }

    response = requests.post(f"{BASE_URL}/recommend", json=data)

    if response.status_code == 200:
        recommendations = response.json()
        if recommendations:
            st.success("Recommended Products")
            st.dataframe(recommendations)
        else:
            st.warning("No recommended products found")