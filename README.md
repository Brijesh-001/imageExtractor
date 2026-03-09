# 📸 Image Text Extractor + Translator + Speaker

This project is a **Natural Language Processing (NLP) application** that extracts text from images using OCR, reads the extracted text aloud, and translates it into different languages.

The application is built using **Python** and provides a simple **web interface using Streamlit**.

---

## 🚀 Features

* 📤 Upload an image containing text
* 🖼 Display the uploaded image
* ⚫ Convert image to grayscale for better OCR accuracy
* 🔍 Extract text from the image using OCR
* 🔊 Listen to the extracted text using text-to-speech
* 🌐 Translate the extracted text into:

  * Kannada
  * French

---

## 🧠 Technologies Used

Frontend:

* Streamlit

Backend:

* Python

Libraries:

* pytesseract
* OpenCV
* Pillow
* NumPy
* deep-translator
* gTTS

OCR Engine:

* Tesseract OCR

---

## ⚙️ Installation

### 1️⃣ Clone the repository

```
git clone https://github.com/Brijesh-001/imageExtractor.git
cd imageExtractor
```

### 2️⃣ Install required Python libraries

```
pip install streamlit pytesseract pillow opencv-python numpy deep-translator gtts
```

### 3️⃣ Install Tesseract OCR

Download and install from:

https://github.com/UB-Mannheim/tesseract/wiki

Default installation path:

```
C:\Program Files\Tesseract-OCR
```

---

## ▶️ Running the Application

Run the Streamlit app:

```
streamlit run app.py
```

Then open in your browser:

```
http://localhost:8501
```

---

## 🧩 Project Workflow

```
Image Upload
      ↓
Image Preprocessing (Grayscale)
      ↓
Text Extraction (OCR)
      ↓
Display Extracted Text
      ↓
Text-to-Speech
      ↓
Translation (Kannada / French)
```

---

## 📷 Example

Upload an image containing text →
The system will:

1. Extract the text
2. Read the text aloud
3. Translate it into another language

---

## 📚 Applications

This project demonstrates real-world NLP applications such as:

* Document digitization
* Image-based translation
* Assistive technologies for reading text aloud
* Multilingual text processing

---

## 👨‍💻 Author

Brijesh

GitHub:
https://github.com/Brijesh-001

---

## 📄 License

This project is for educational purposes.
