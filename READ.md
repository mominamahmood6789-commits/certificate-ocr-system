# Certificate OCR System

## Description
This project is a simple Certificate OCR System developed using Python and FastAPI. Users can upload a certificate in PDF, JPG, or PNG format. The system uses Tesseract OCR to extract text from the certificate and displays important information like Name, Certificate Name, Issuer, and Date.

## Features
- Upload PDF, JPG, or PNG certificates
- Convert PDF to image
- Extract text using Tesseract OCR
- Display extracted information
- Show original OCR text

## Technologies Used
- Python
- FastAPI
- Tesseract OCR
- OpenCV
- pdf2image
- Pillow
- HTML
- CSS

## How to Run
1. Open the project folder.
2. Run:
py -m uvicorn main:app --reload

3. Open:
http://127.0.0.1:8000

4. Upload a certificate and click **Extract Information**.

## Author
Momina Mahmood