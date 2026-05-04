from csv import reader
from email.mime import image
import cv2
import os, sys
import easyocr
import re
print(easyocr.__file__)
US_STATES = {
        "ALABAMA","ALASKA","ARIZONA","ARKANSAS","CALIFORNIA","COLORADO","CONNECTICUT",
        "DELAWARE","FLORIDA","GEORGIA","HAWAII","IDAHO","ILLINOIS","INDIANA","IOWA",
        "KANSAS","KENTUCKY","LOUISIANA","MAINE","MARYLAND","MASSACHUSETTS","MICHIGAN",
        "MINNESOTA","MISSISSIPPI","MISSOURI","MONTANA","NEBRASKA","NEVADA",
        "NEWHAMPSHIRE","NEWJERSEY","NEWMEXICO","NEWYORK","NORTHCAROLINA",
        "NORTHDAKOTA","OHIO","OKLAHOMA","OREGON","PENNSYLVANIA","RHODEISLAND",
        "SOUTHCAROLINA","SOUTHDAKOTA","TENNESSEE","TEXAS","UTAH","VERMONT",
        "VIRGINIA","WASHINGTON","WESTVIRGINIA","WISCONSIN","WYOMING"
    }

def resource_path(relative):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative)
    return os.path.join(os.path.abspath("."), relative)

def detect_plate_number(image_path):
    # OCR
    model_dir = resource_path("EasyOCR/model")
    reader = easyocr.Reader(['en'], model_storage_directory=model_dir)

    results = reader.readtext(image_path, detail=1)

    plate_text, confidence = pick_plate_candidate(results)
    return plate_text, confidence

def clean_plate_text(text):
    # Keep only A–Z and 0–9
    return re.sub(r'[^A-Z0-9]', '', text.upper())

def pick_plate_candidate(results):
    candidates = []

    for bbox, text, conf in results:
        cleaned = clean_plate_text(text)

        if any(state in cleaned for state in US_STATES):
            continue

        # Typical US plate length
        if 4 <= len(cleaned) <= 13:
            candidates.append((cleaned, conf))

    if not candidates:
        return "", 0.0

    best_text, best_conf = max(candidates, key=lambda x: x[1])
    best_conf_percent = round(float(best_conf * 100), 2)
    return best_text, best_conf_percent

def test(photo_path):
    # Test the plate detection
    results = detect_plate_number(photo_path)
    print(results)

#photo_path_hard = r"C:\Users\CurtisCanby\OneDrive\Desktop\plate_pics\artisticoperations-cadillac-2864872_1920.jpg"
#photo_path_easy = r"C:\Users\CurtisCanby\OneDrive\Desktop\car_pic.jpg"
#finaltest = r"C:\Users\CurtisCanby\OneDrive\Desktop\picturetest.webp"
#test(finaltest)