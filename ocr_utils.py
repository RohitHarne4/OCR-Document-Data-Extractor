import cv2
import pytesseract
import re
import numpy as np
from pdf2image import convert_from_path

# Configure pytesseract path (Windows default)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text_from_image(filepath: str) -> str:
    img = cv2.imread(filepath)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]
    return pytesseract.image_to_string(gray, config='--oem 3 --psm 6')

def extract_text_from_pdf(filepath: str) -> str:
    text = ""
    try:
        pages = convert_from_path(filepath, dpi=300)
        for page in pages:
            cv_img = cv2.cvtColor(np.array(page), cv2.COLOR_RGB2BGR)
            gray = cv2.cvtColor(cv_img, cv2.COLOR_BGR2GRAY)
            gray = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]
            text += pytesseract.image_to_string(gray, config='--oem 3 --psm 6') + "\n"
    except Exception as e:
        print(f"Error reading PDF: {e}")
    return text

def extract_data(text: str):
    data = {"aadhaar": {}, "pan": {}, "bank": {}, "generic": {}}

    # Aadhaar
    aadhaar = re.search(r'\b\d{4}\s\d{4}\s\d{4}\b', text)
    dob = re.search(r'\d{2}[/-]\d{2}[/-]\d{4}', text, re.IGNORECASE)
    aadhaar_name = re.search(r'Name[:\-]?\s*([A-Z][a-zA-Z\s]+)', text)

    if aadhaar:
        data["aadhaar"]["Aadhaar Number"] = aadhaar.group()
    if dob:
        data["aadhaar"]["DOB"] = dob.group()
        data["pan"]["DOB"] = dob.group()
    if aadhaar_name:
        data["aadhaar"]["Name"] = aadhaar_name.group(1).strip()

    # PAN
    pan = re.search(r'\b[A-Z]{5}[0-9]{4}[A-Z]\b', text)
    pan_name = re.search(r'Name[:\-]?\s*([A-Z][a-zA-Z\s]+)', text)
    if pan:
        data["pan"]["PAN Number"] = pan.group()
    if pan_name:
        data["pan"]["Name"] = pan_name.group(1).strip()

    # Bank
    ifsc = re.search(r'\b[A-Z]{4}0[A-Z0-9]{6}\b', text)
    acc = re.search(r'\b\d{9,18}\b', text)
    bank_name = re.search(r'(State Bank|HDFC|ICICI|Axis|Bank of India|Punjab National|Union Bank)', text, re.IGNORECASE)
    acc_holder = re.search(r'(?:A/c Holder|Account Holder|Name)[:\-]?\s*([A-Z][a-zA-Z\s]+)', text)

    if ifsc:
        data["bank"]["IFSC Code"] = ifsc.group()
    if acc:
        data["bank"]["Account Number"] = acc.group()
    if bank_name:
        data["bank"]["Bank Name"] = bank_name.group()
    if acc_holder:
        data["bank"]["Account Holder"] = acc_holder.group(1).strip()

    # Generic catch (transactions)
    matches = re.findall(r'\d{2}[/-]\d{2}[/-]\d{4}.*?\d+\.\d{2}', text)
    if matches:
        data["generic"]["Transactions"] = matches

    return data
