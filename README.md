# 🧾 AI Invoice Analyzer & Expense Classifier

An AI-powered backend application that extracts structured information from invoice images using OCR, NLP, and Machine Learning.

This project automates invoice understanding by reading invoice images, extracting key details, and classifying expenses into meaningful categories.

---

## 🚀 Features

- 📤 Upload invoice images (PNG/JPG)
- 🔍 OCR-based text extraction using **Tesseract**
- 🧠 Information extraction using **Regex & NLP**
- 🏷️ Automatic expense classification using **Machine Learning**
- ⚡ REST API built with **FastAPI**
- 🧪 Interactive API testing via **Swagger UI**

---

## 🛠️ Tech Stack

- **Python**
- **FastAPI**
- **Tesseract OCR**
- **pytesseract**
- **scikit-learn**
- **Pillow (PIL)**
- **Regex / NLP**
- **Swagger UI**

---

## 🧠 How It Works

1. User uploads an invoice image via API  
2. OCR extracts raw text from the image  
3. NLP & regex extract:
   - Total amount
   - Date (if available)
4. Machine Learning model classifies the expense into:
   - Food
   - Travel
   - Office
   - Utilities
5. API returns structured JSON response  

---

## 📸 Demo (Swagger UI)

Example API response:

```json
{
  "total": "12",
  "date": "Not Found",
  "category": "Utilities"
}



