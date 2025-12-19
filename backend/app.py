from fastapi import FastAPI, UploadFile
from PIL import Image
import pytesseract
import io

from parse_invoice import extract_total, extract_date
from classifier import predict_category

app = FastAPI()

@app.post("/analyze")
async def analyze_invoice(file: UploadFile):
    image = Image.open(io.BytesIO(await file.read()))
    text = pytesseract.image_to_string(image)

    return {
        "total": extract_total(text),
        "date": extract_date(text),
        "category": predict_category(text)
    }
