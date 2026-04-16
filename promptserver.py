import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("⚖️ Product Comparison Dashboard")

# ---------------------------
# MOCK PRODUCT DATABASE
# ---------------------------
products = [
    {"brand": "nike", "title": "Air Max", "price": 120, "rating": 4.6},
    {"brand": "nike", "title": "Revolution", "price": 80, "rating": 4.3},
    {"brand": "nike", "title": "Pegasus", "price": 110, "rating": 4.5},

    {"brand": "puma", "title": "RS-X", "price": 90, "rating": 4.4},
    {"brand": "puma", "title": "Flyer", "price": 70, "rating": 4.2},
    {"brand": "puma", "title": "Velocity", "price": 85, "rating": 4.3},
]

df = pd.DataFrame(products)

# ---------------------------
# USER INPUT (PRODUCT LEVEL)
# ---------------------------
brand_a = st.text_input("Enter Brand A", "nike")
product_a = st.text_input("Enter Product A Name", "Air Max")

brand_b = st.text_input("Enter Brand B", "puma")
product_b = st.text_input("Enter Product B Name", "RS-X")

# ---------------------------
# FILTER FUNCTION
# ---------------------------
def get_product(brand, product):
    result = df[
        (df["brand"].str.lower() == brand.lower()) &
        (df["title"].str.lower() == product.lower())
    ]
    return result


# ---------------------------
# COMPARE BUTTON
# ---------------------------
if st.button("Compare Products"):

    a = get_product(brand_a, product_a)
    b = get_product(brand_b, product_b)

    if a.empty or b.empty:
        st.error("Product not found. Check spelling.")
    else:

        # ---------------------------
        # TABLE OUTPUT
        # ---------------------------
        st.subheader("📊 Comparison Table")

        comparison_df = pd.DataFrame({
            "Brand": [brand_a, brand_b],
            "Product": [a.iloc[0]["title"], b.iloc[0]["title"]],
            "Price": [a.iloc[0]["price"], b.iloc[0]["price"]],
            "Rating": [a.iloc[0]["rating"], b.iloc[0]["rating"]],
        })

        st.table(comparison_df)

        # ---------------------------
        # GRAPH
        # ---------------------------
        st.subheader("📈 Price vs Rating Graph")

        fig, ax = plt.subplots()

        labels = [a.iloc[0]["title"], b.iloc[0]["title"]]
        prices = [a.iloc[0]["price"], b.iloc[0]["price"]]
        ratings = [a.iloc[0]["rating"], b.iloc[0]["rating"]]

        x = range(len(labels))

        ax.bar(x, prices, label="Price")
        ax.bar(x, ratings, bottom=prices, label="Rating (stacked)")

        ax.set_xticks(x)
        ax.set_xticklabels(labels)

        ax.set_ylabel("Value")
        ax.legend()

        st.pyplot(fig)

        # ---------------------------
        # FINAL RESULT
        # ---------------------------
        st.subheader("🏁 Recommendation")

        score_a = a.iloc[0]["rating"] - (a.iloc[0]["price"] / 100)
        score_b = b.iloc[0]["rating"] - (b.iloc[0]["price"] / 100)

        if score_a > score_b:
            st.success(f"{brand_a} - {product_a} is better value for money")
        else:
            st.success(f"{brand_b} - {product_b} is better value for money")