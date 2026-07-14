from fastapi import FastAPI, Request, UploadFile, File
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import shutil
import pytesseract
from pdf2image import convert_from_path
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

POPPLER_PATH = r"C:\Users\Momina\Downloads\Release-26.02.0-0\poppler-26.02.0\Library\bin"

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@app.post("/upload")
async def upload_file(request: Request, file: UploadFile = File(...)):

    file_path = "uploads/" + file.filename

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    if file.filename.lower().endswith(".pdf"):
        pages = convert_from_path(
            file_path,
            poppler_path=POPPLER_PATH
        )
        text = pytesseract.image_to_string(pages[0])
    else:
        image = Image.open(file_path)
        text = pytesseract.image_to_string(image)

    # Extract Information
    name = "Not Found"
    certificate = "Not Found"
    issuer = "Not Found"
    date = "Not Found"

    lines = text.split("\n")

    # Find Name
    for i in range(len(lines)):
        if "ISSUED TO" in lines[i].upper():
            if i + 1 < len(lines):
                name = lines[i + 1].strip()

    # Certificate Name
    if len(lines) > 0:
        certificate = lines[0].strip()

    # Date
    for line in lines:
        if "Issued on:" in line:
            date = line.split("Issued on:")[1].split("|")[0].strip()

    # Issuer
    for line in lines:
        if "Issued by:" in line:
            issuer = line.split("Issued by:")[1].strip()

    return templates.TemplateResponse(
        request=request,
        name="result.html",
        context={
            "filename": file.filename,
            "text": text,
            "name": name,
            "certificate": certificate,
            "issuer": issuer,
            "date": date
        }
    )