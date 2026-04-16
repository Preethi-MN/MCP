import streamlit as st

st.set_page_config(page_title="Product Comparison", page_icon="🔍")

st.title("🔍 Product Comparison App (Offline)")

# Simple product database (you can expand this)
PRODUCT_DATA = {
    "iphone 15": {
        "performance": 9,
        "battery": 7,
        "camera": 9,
        "price": "High"
    },
    "samsung s23": {
        "performance": 8,
        "battery": 9,
        "camera": 8,
        "price": "Medium"
    },
    "oneplus 12": {
        "performance": 8,
        "battery": 8,
        "camera": 7,
        "price": "Medium"
    },
    "google pixel 8": {
        "performance": 8,
        "battery": 7,
        "camera": 10,
        "price": "High"
    }
}

# Input
query = st.text_input("Enter product to compare (e.g. iphone 15 vs samsung s23)")

if st.button("Compare"):

    if not query or "vs" not in query.lower():
        st.warning("⚠️ Please enter in format: Product1 vs Product2")
    else:
        try:
            # Split input
            product1, product2 = [x.strip().lower() for x in query.split("vs")]

            # Check if products exist
            if product1 not in PRODUCT_DATA or product2 not in PRODUCT_DATA:
                st.error("❌ One or both products not found in database.")
                st.info(f"Available products: {', '.join(PRODUCT_DATA.keys())}")
            else:
                p1 = PRODUCT_DATA[product1]
                p2 = PRODUCT_DATA[product2]

                st.subheader(f"🆚 {product1.upper()} vs {product2.upper()}")

                # Comparison Table
                st.subheader("⚖️ Quick Comparison")

                comparison_data = {
                    "Feature": ["Performance", "Battery", "Camera", "Price"],
                    product1: [p1["performance"], p1["battery"], p1["camera"], p1["price"]],
                    product2: [p2["performance"], p2["battery"], p2["camera"], p2["price"]],
                }

                st.table(comparison_data)

                # Chart (only numeric values)
                st.subheader("📈 Visual Comparison")

                chart_data = {
                    product1: [p1["performance"], p1["battery"], p1["camera"]],
                    product2: [p2["performance"], p2["battery"], p2["camera"]],
                }

                st.bar_chart(chart_data)

                # Simple AI-like verdict logic
                st.subheader("🤖 Verdict")

                p1_score = p1["performance"] + p1["battery"] + p1["camera"]
                p2_score = p2["performance"] + p2["battery"] + p2["camera"]

                if p1_score > p2_score:
                    st.success(
                        f"👉 {product1.upper()} is overall better based on specs.\n\n"
                        f"✔ More powerful performance or features."
                    )
                elif p2_score > p1_score:
                    st.success(
                        f"👉 {product2.upper()} is overall better based on specs.\n\n"
                        f"✔ Better balanced performance."
                    )
                else:
                    st.info("⚖️ Both products are equally matched!")

        except Exception as e:
            st.error(f"❌ Error: {e}")