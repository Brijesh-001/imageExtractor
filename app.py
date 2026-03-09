import streamlit as st
import pytesseract
from PIL import Image
import cv2
import numpy as np
from deep_translator import GoogleTranslator
from gtts import gTTS
import tempfile

# # Tesseract path
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

st.title("📸 Image Text Extractor + Translator + Speaker")

uploaded_file = st.file_uploader("Upload Image", type=["png","jpg","jpeg"])

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.subheader("Original Image")
    st.image(image, use_container_width=True)

    img_array = np.array(image)

    # Convert to grayscale
    if len(img_array.shape) == 3:
        gray = cv2.cvtColor(img_array, cv2.COLOR_BGR2GRAY)
    else:
        gray = img_array

    st.subheader("Grayscale Image")
    st.image(gray, clamp=True)

    # OCR
    custom_config = r'--oem 3 --psm 6'
    extracted_text = pytesseract.image_to_string(gray, config=custom_config)

    col1, col2 = st.columns([5,1])

    with col1:
        st.subheader("Extracted Text")
        st.write(extracted_text)

    # 🔊 Speaker Button
    with col2:
        if st.button("🔊"):
            if extracted_text.strip() != "":
                tts = gTTS(text=extracted_text, lang="en")

                tmp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
                tts.save(tmp_file.name)

                st.audio(tmp_file.name)

    if extracted_text.strip() != "":

        st.subheader("Choose Translation Language")

        col3, col4 = st.columns(2)

        with col3:
            if st.button("Translate to Kannada"):
                translated = GoogleTranslator(source='auto', target='kn').translate(extracted_text)

                st.subheader("Kannada Translation")
                st.write(translated)

        with col4:
            if st.button("Translate to French"):
                translated = GoogleTranslator(source='auto', target='fr').translate(extracted_text)

                st.subheader("French Translation")
                st.write(translated)