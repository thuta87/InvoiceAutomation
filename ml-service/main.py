import os
import uuid
import shutil

from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse

from pdf2image import convert_from_path
from PIL import Image
import pytesseract
import cv2
import numpy as np

from parser.invoice_parser import parse_invoice


# ----------------------------------------
# CONFIG
# ----------------------------------------

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# 🔥 Set Tesseract path (IMPORTANT for Windows)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


# ----------------------------------------
# FASTAPI APP
# ----------------------------------------

#app = FastAPI()
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 🔥 for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------------------------
# IMAGE PREPROCESSING (VERY IMPORTANT)
# ----------------------------------------

def preprocess_image(image: Image.Image):

    img = np.array(image)

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Denoise
    gray = cv2.medianBlur(gray, 3)

    # Threshold (improves OCR accuracy)
    _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)

    return thresh


# ----------------------------------------
# OCR FUNCTION
# ----------------------------------------

def run_tesseract_ocr(image: Image.Image):

    processed = preprocess_image(image)

    text = pytesseract.image_to_string(
        processed,
        lang='eng',
        config='--oem 3 --psm 6'
    )

    return text


# ----------------------------------------
# PDF → TEXT
# ----------------------------------------

def extract_text_from_pdf(file_path: str):

    images = convert_from_path(file_path)

    full_text = ""

    for img in images:
        text = run_tesseract_ocr(img)
        full_text += "\n" + text

    return full_text


# ----------------------------------------
# IMAGE → TEXT
# ----------------------------------------

def extract_text_from_image(file_path: str):

    image = Image.open(file_path)

    return run_tesseract_ocr(image)


# ----------------------------------------
# API ENDPOINT
# ----------------------------------------

@app.post("/extract")
async def extract_invoice(file: UploadFile = File(...)):

    try:
        # Save file
        file_id = str(uuid.uuid4())
        file_path = os.path.join(UPLOAD_DIR, file_id + "_" + file.filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Detect file type
        if file.filename.lower().endswith(".pdf"):
            text = extract_text_from_pdf(file_path)
        else:
            text = extract_text_from_image(file_path)

        # Parse invoice
        parsed = parse_invoice(text)

        return {
            "raw_text": text[:1000],  # preview only
            "invoice": parsed
        }

    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e)}
        )