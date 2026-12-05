import io
import logging
from collections.abc import Callable
from pathlib import PurePath

import docx
from docx.oxml.ns import qn
from fastapi import FastAPI, HTTPException, UploadFile
from fastapi.staticfiles import StaticFiles
from pypdf import PasswordType, PdfReader

MAX_FILE_SIZE_BYTES = 20 * 1024 * 1024

UNSUPPORTED_TYPE_MESSAGE = (
    "This file type is not supported. Upload a PDF or a Word (.docx) file. "
    "Save older .doc files as .docx first."
)
TOO_LARGE_MESSAGE = "This file is larger than 20 MB. Upload a smaller file."
UNREADABLE_MESSAGE = (
    "This file could not be read. It may be damaged or password protected. "
    "Save an unprotected copy and upload it again."
)
NO_TEXT_MESSAGE = (
    "No text was found in this file. It may be a scanned document, which is not "
    "supported. Upload a PDF or Word file with selectable text."
)


def pdf_has_text(content: bytes) -> bool:
    reader = PdfReader(io.BytesIO(content))
    # An empty password opens PDFs that only restrict permissions.
    if reader.is_encrypted and reader.decrypt("") == PasswordType.NOT_DECRYPTED:
        raise ValueError("The PDF is password protected")
    return any(page.extract_text().strip() for page in reader.pages)


def word_has_text(content: bytes) -> bool:
    body = docx.Document(io.BytesIO(content)).element.body
    # Searching every text element also covers tables and content controls,
    # which the document's paragraph list leaves out.
    return any((element.text or "").strip() for element in body.iter(qn("w:t")))


TEXT_CHECKS = {".pdf": pdf_has_text, ".docx": word_has_text}


def find_text_check(filename: str) -> Callable[[bytes], bool]:
    extension = PurePath(filename).suffix.lower()
    if extension not in TEXT_CHECKS:
        raise HTTPException(415, UNSUPPORTED_TYPE_MESSAGE)
    return TEXT_CHECKS[extension]


def read_within_limit(file: UploadFile) -> bytes:
    # One byte past the limit is enough to tell that a file is too large.
    content = file.file.read(MAX_FILE_SIZE_BYTES + 1)
    if len(content) > MAX_FILE_SIZE_BYTES:
        raise HTTPException(413, TOO_LARGE_MESSAGE)
    return content


def require_text(content: bytes, has_text: Callable[[bytes], bool]) -> None:
    try:
        text_found = has_text(content)
    # The parsers raise many unrelated exception types for bad files.
    except Exception as error:
        logging.exception("Could not read the uploaded file")
        raise HTTPException(422, UNREADABLE_MESSAGE) from error
    if not text_found:
        raise HTTPException(422, NO_TEXT_MESSAGE)


# The built-in docs pages load files from a CDN, and this app is local only.
app = FastAPI(docs_url=None, redoc_url=None)


# A plain function runs in a thread pool, so parsing does not block the event loop.
@app.post("/api/agreements")
def upload_agreement(file: UploadFile):
    filename = file.filename or ""
    has_text = find_text_check(filename)
    content = read_within_limit(file)
    require_text(content, has_text)
    return {"filename": filename}


# Mounted last so it does not capture the API routes.
app.mount("/", StaticFiles(directory="static", html=True))
