import streamlit as st

CATEGORIES = {
    "Laptops": [
        {
            "name": "AI Workstation Pro",
            "brand": "Vertex",
            "price": "$1,899",
            "details": "16GB RAM, RTX 4060, 1TB SSD — ideal for model training and productivity.",
            "image": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?auto=format&fit=crop&w=800&q=80",
        },
        {
            "name": "Portable Creator Laptop",
            "brand": "Nimble",
            "price": "$1,499",
            "details": "Lightweight, fast, and optimized for AI development on the go.",
            "image": "https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=800&q=80",
        },
    ],
    "Phones": [
        {
            "name": "Smart Camera X",
            "brand": "NovaTech",
            "price": "$799",
            "details": "Top camera quality, long battery life, and fluid performance.",
            "image": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?auto=format&fit=crop&w=800&q=80",
        },
        {
            "name": "All-day Power Phone",
            "brand": "Pulse",
            "price": "$699",
            "details": "Solid performance, fast charge, and a premium user experience.",
            "image": "https://images.unsplash.com/photo-1512499617640-c2f9991186a3?auto=format&fit=crop&w=800&q=80",
        },
    ],
    "Headphones": [
        {
            "name": "Noise Cancel Pro",
            "brand": "Aura",
            "price": "$249",
            "details": "Comfortable fit, rich audio, and premium noise cancellation.",
            "image": "https://images.unsplash.com/photo-1519671482749-fd09be7ccebf?auto=format&fit=crop&w=800&q=80",
        },
        {
            "name": "Studio Wireless",
            "brand": "SoundCore",
            "price": "$199",
            "details": "Long battery life and crystal-clear sound for work and leisure.",
            "image": "https://images.unsplash.com/photo-1518444024867-7329a14f4b35?auto=format&fit=crop&w=800&q=80",
        },
    ],
    "Cameras": [
        {
            "name": "Creator Cam",
            "brand": "Frame",
            "price": "$1,099",
            "details": "4K capture, low-light clarity, and intelligent stabilization.",
            "image": "https://images.unsplash.com/photo-1519183071298-a2962f8a5afc?auto=format&fit=crop&w=800&q=80",
        },
        {
            "name": "Vlog Master",
            "brand": "Beam",
            "price": "$949",
            "details": "Compact, versatile, and perfect for content creators.",
            "image": "https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?auto=format&fit=crop&w=800&q=80",
        },
    ],
    "Smart Home": [
        {
            "name": "Voice Hub",
            "brand": "HomeIQ",
            "price": "$179",
            "details": "Smart control for lights, climate, and entertainment.",
            "image": "https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=800&q=80",
        },
        {
            "name": "Security Sense",
            "brand": "Guardian",
            "price": "$229",
            "details": "Intelligent monitoring, alerts, and easy remote access.",
            "image": "https://images.unsplash.com/photo-1507679799987-c73779587ccf?auto=format&fit=crop&w=800&q=80",
        },
    ],
}

KEYWORDS = {
    "laptop": "Laptops",
    "notebook": "Laptops",
    "computer": "Laptops",
    "phone": "Phones",
    "smartphone": "Phones",
    "camera": "Cameras",
    "headphone": "Headphones",
    "earbud": "Headphones",
    "smart home": "Smart Home",
    "speaker": "Smart Home",
}

st.set_page_config(page_title="AI Recommender", page_icon="🤖", layout="wide")

st.markdown(
    "<style>"
    "body, .stApp, .css-1lcbmhc, .css-1d391kg {background-color: #0B1220 !important; color: #E6E8F0 !important;}"
    "div.block-container, section.main {background-color: #0B1220 !important; color: #E6E8F0 !important;}"
    ".stSidebar {background-color: #0E1A33 !important; color: #E6E8F0 !important;}"
    "label, .stTextInput label, .stSelectbox label, .stButton>button {color: #E6E8F0 !important;}"
    ".stButton>button {background-color: #1F4E79 !important; border-color: #1F4E79 !important; color: #F8FAFF !important;}"
    "</style>",
    unsafe_allow_html=True,
)

st.title("AI Recommender")
st.markdown("##### Smart product recommendations with price and brand insights.")

with st.sidebar:
    st.header("Search options")
    selected_category = st.selectbox(
        "Category",
        ["Auto-detect"] + list(CATEGORIES.keys()),
    )
    st.markdown("---")
    st.write("**Example search phrases**")
    st.write("• laptop for AI work")
    st.write("• phone with best camera")
    st.write("• premium noise cancelling headphone")
    st.write("• smart home speaker setup")

query = st.text_input("Enter search phrase", value="laptop for AI work")

if st.button("Get Recommendation"):
    query = query.strip()
    if not query:
        st.error("Please enter a search phrase.")
    else:
        category = selected_category
        if category == "Auto-detect":
            category = next((c for k, c in KEYWORDS.items() if k in query.lower()), "Generic")

        if category not in CATEGORIES:
            st.warning("No category detected. Please refine your search.")
        else:
            st.subheader(f"Top recommendations for {category}")
            cols = st.columns(2)
            for item, col in zip(CATEGORIES[category], cols):
                col.image(item["image"], width=360)
                col.markdown(f"### {item['name']}")
                col.write(f"**Brand:** {item['brand']}  |  **Price:** {item['price']}")
                col.write(item["details"])

        st.markdown("---")
        st.write(f"**Search:** {query}")
        st.write(f"**Category:** {category}")
