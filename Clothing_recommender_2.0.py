import streamlit as st

st.set_page_config(page_title="AI Clothing Recommender", page_icon="👗")
st.title("👗 AI Clothing Style Recommender 2.0")

st.write("""
Welcome to your **personal fashion assistant** 👋  
Just enter a few details below — and I’ll help you find outfits that fit your **body type, gender, and season** perfectly!
""")

col1, col2 = st.columns(2)
with col1:
    height = st.number_input("📏 Height (cm):", min_value=100, max_value=250, step=1)
    body_type = st.selectbox("💪 Body Type:", ["Thin", "Medium", "Medium to Fat", "Fat"])
with col2:
    weight = st.number_input("⚖️ Weight (kg):", min_value=30, max_value=200, step=1)
    gender = st.selectbox("🚻 Gender:", ["Male", "Female", "Unisex"])

uploaded_image = st.file_uploader("📸 Upload your photo (optional):", type=["jpg", "jpeg", "png"])
style = st.selectbox("🎨 Choose clothing style:", ["Casual", "Formal", "Party"])
season = st.selectbox("🌦️ Select season:", ["Summer", "Winter", "Rainy"])

def suggest_outfit(style, body_type, gender, season):
    base = {
        "Casual": {
            "Thin": "slim-fit jeans with a comfy tee or a casual hoodie.",
            "Medium": "chinos or denim with polo shirts or light jackets.",
            "Medium to Fat": "straight-fit trousers and darker tops for balance.",
            "Fat": "loose but structured shirts and dark jeans for a flattering casual vibe."
        },
        "Formal": {
            "Thin": "tailored suits or blazers to define your frame.",
            "Medium": "classic fit suits in neutral tones work best.",
            "Medium to Fat": "single-breasted suits with vertical patterns create a sleek look.",
            "Fat": "structured blazers with darker shades give an elegant finish."
        },
        "Party": {
            "Thin": "slim-fit shirts with bold prints or shiny textures for volume.",
            "Medium": "smart shirts with accessories like chains or belts.",
            "Medium to Fat": "dark shirts with fitted trousers — classy and comfortable.",
            "Fat": "dark elegant shirts with minimal patterns for confidence."
        }
    }

    gender_tips = {
        "Male": "Pair with stylish sneakers or loafers to complete the look.",
        "Female": "Add subtle jewelry or a statement bag to elevate the outfit.",
        "Unisex": "Keep it simple and balanced with comfortable shoes."
    }

    season_tips = {
        "Summer": "☀️ Choose breathable fabrics like cotton or linen.",
        "Winter": "❄️ Layer up — sweaters or jackets in soft wool blends work wonders.",
        "Rainy": "🌧️ Go for quick-dry fabrics and water-resistant shoes."
    }

    outfit = base[style][body_type]
    return f"For a {season.lower()} {style.lower()} look, try {outfit} {gender_tips[gender]} {season_tips[season]}"

st.markdown("---")

if st.button("💡 Get My Outfit Suggestion"):
    suggestion = suggest_outfit(style, body_type, gender, season)
    st.success("### 👚 Recommended Outfit Just for You:")
    st.write(suggestion)

    if uploaded_image:
        st.image(uploaded_image, caption="📸 Your Uploaded Photo", use_column_width=True)
