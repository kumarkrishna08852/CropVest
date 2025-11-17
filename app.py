import streamlit as st
from PIL import Image
import os

st.set_page_config(page_title="CROPVEST", layout="wide")

# Load CSS
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---- HERO SECTION ----
st.markdown("""
<div class="hero">
    <h1>CROPVEST</h1>
    <p>The next-gen autonomous solar-powered mower & crop harvester designed for modern farming.</p>
</div>
""", unsafe_allow_html=True)

# ---- FEATURES SECTION ----
st.markdown("<h2 class='section-title'>Key Features</h2>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("<div class='feature-card'><h3>Autonomous Navigation</h3><p>Smart sensors allow obstacle detection and precision path planning.</p></div>", unsafe_allow_html=True)

with col2:
    st.markdown("<div class='feature-card'><h3>Solar Powered</h3><p>Unlimited runtime using high-efficiency solar panels.</p></div>", unsafe_allow_html=True)

with col3:
    st.markdown("<div class='feature-card'><h3>Dual Purpose</h3><p>Mows grass & harvests crops with interchangeable attachments.</p></div>", unsafe_allow_html=True)

# ---- GALLERY SECTION ----
st.markdown("<h2 class='section-title'>Gallery</h2>", unsafe_allow_html=True)

img_folder = "assets"
images = ["photo 2.jpg", "photo1.png", "photo 3.jpg", "photo 4.jpg"]  # photo2 first

gallery_cols = st.columns(4)

for col, img in zip(gallery_cols, images):
    path = os.path.join(img_folder, img)
    image = Image.open(path)
    col.image(image, use_container_width=True)

# ---- CTA SECTION ----
st.markdown("""
<div class="cta-box">
    <h2>Transform Your Farming Today</h2>
    <p>Reliable. Efficient. Eco-friendly. The future of agriculture starts here.</p>
    <a href="#" class="cta-button">Contact Us</a>
</div>
""", unsafe_allow_html=True)
