import streamlit as st
import random

st.set_page_config(page_title="AI Product Comparison", page_icon="🔍")

st.title("🔍 AI Product Comparison (No API)")

# Input
query = st.text_input("Enter product to compare (e.g. Nike vs Adidas)")

if st.button("Compare"):

    if not query or "vs" not in query.lower():
        st.warning("⚠️ Please enter in format: Brand1 vs Brand2")
    else:
        # Split products
        brand1, brand2 = query.lower().split("vs")
        brand1 = brand1.strip().title()
        brand2 = brand2.strip().title()

        st.subheader(f"🆚 {brand1} vs {brand2}")

        # 🔥 Simulated Data Generator
        def generate_data(brand):
            return {
                "price": f"₹{random.randint(2000, 10000)}",
                "rating": round(random.uniform(3.5, 5.0), 1),
                "quality": random.choice(["High", "Medium", "Premium"]),
                "durability": random.choice(["Good", "Excellent", "Average"])
            }

        data1 = generate_data(brand1)
        data2 = generate_data(brand2)

        # 📊 Table
        st.subheader("📊 Comparison Table")

        table_data = {
            "Feature": ["Price", "Rating", "Quality", "Durability"],
            brand1: [data1["price"], data1["rating"], data1["quality"], data1["durability"]],
            brand2: [data2["price"], data2["rating"], data2["quality"], data2["durability"]]
        }

        st.table(table_data)

        # 📈 Chart
        st.subheader("📈 Visual Comparison")

        chart_data = {
            brand1: [data1["rating"], random.randint(6, 10), random.randint(6, 10)],
            brand2: [data2["rating"], random.randint(6, 10), random.randint(6, 10)]
        }

        st.bar_chart(chart_data)

        # 👍 Pros & Cons
        st.subheader("👍 Pros & 👎 Cons")

        st.markdown(f"### {brand1}")
        st.write("✔ Good quality")
        st.write("✔ Stylish design")
        st.write("❌ Slightly expensive")

        st.markdown(f"### {brand2}")
        st.write("✔ Affordable")
        st.write("✔ Durable")
        st.write("❌ Average design")

        # 🤖 Smart Verdict (AI-like logic)
        st.subheader("🤖 Final Verdict")

        if data1["rating"] > data2["rating"]:
            winner = brand1
        else:
            winner = brand2

        st.success(
            f"🏆 {winner} is the better choice based on overall rating and quality.\n\n"
            f"👉 Choose {brand1} for premium experience.\n"
            f"👉 Choose {brand2} for budget-friendly option."
        )