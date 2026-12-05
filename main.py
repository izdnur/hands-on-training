import io
import logging
from collections.abc import Callable
from pathlib import PurePath

import docx
from docx.oxml.ns import qn
from fastapi import FastAPI, HTTPException, UploadFile
from fastapi.staticfiles import StaticFiles
from pydantic import ValidationError
from pypdf import PasswordType, PdfReader

from review import MAX_AGREEMENT_CHARACTERS, AgreementText, review_agreement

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
TOO_LONG_MESSAGE = (
    "This agreement is too long to review. Upload a document with no more than "
    f"{MAX_AGREEMENT_CHARACTERS:,} characters of text."
)
REVIEW_FAILED_MESSAGE = (
    "The review could not be completed. Check that Ollama is running and the model "
    "is installed, then try again."
)


def extract_pdf_text(content: bytes) -> str:
    reader = PdfReader(io.BytesIO(content))
    # An empty password opens PDFs that only restrict permissions.
    if reader.is_encrypted and reader.decrypt("") == PasswordType.NOT_DECRYPTED:
        raise ValueError("The PDF is password protected")
    return "\n".join(page.extract_text() for page in reader.pages)


def extract_word_text(content: bytes) -> str:
    body = docx.Document(io.BytesIO(content)).element.body
    pieces = []
    # Searching every paragraph and text element also covers tables and content
    # controls, which the document's paragraph list leaves out.
    for element in body.iter(qn("w:p"), qn("w:t")):
        # Word splits words across text elements, so only paragraphs add a break.
        pieces.append("\n" if element.tag == qn("w:p") else element.text or "")
    return "".join(pieces)


TEXT_EXTRACTORS = {".pdf": extract_pdf_text, ".docx": extract_word_text}


def find_text_extractor(filename: str) -> Callable[[bytes], str]:
    extension = PurePath(filename).suffix.lower()
    if extension not in TEXT_EXTRACTORS:
        raise HTTPException(415, UNSUPPORTED_TYPE_MESSAGE)
    return TEXT_EXTRACTORS[extension]


def read_within_limit(file: UploadFile) -> bytes:
    # One byte past the limit is enough to tell that a file is too large.
    content = file.file.read(MAX_FILE_SIZE_BYTES + 1)
    if len(content) > MAX_FILE_SIZE_BYTES:
        raise HTTPException(413, TOO_LARGE_MESSAGE)
    return content


def extract_text(content: bytes, extractor: Callable[[bytes], str]) -> str:
    try:
        text = extractor(content).strip()
    # The parsers raise many unrelated exception types for bad files.
    except Exception as error:
        logging.exception("Could not read the uploaded file")
        raise HTTPException(422, UNREADABLE_MESSAGE) from error
    if not text:
        raise HTTPException(422, NO_TEXT_MESSAGE)
    return text


def build_agreement(text: str) -> AgreementText:
    try:
        return AgreementText(text=text)
    except ValidationError as error:
        error_type = error.errors()[0]["type"]
        if error_type == "string_too_long":
            raise HTTPException(413, TOO_LONG_MESSAGE) from error
        # Other failures, such as invalid characters from a broken PDF font map,
        # mean the text was not read correctly. Only the error type is logged
        # because the full error quotes the agreement.
        logging.error("Extracted text failed validation: %s", error_type)
        raise HTTPException(422, UNREADABLE_MESSAGE) from error


def run_review(agreement: AgreementText) -> dict[str, object]:
    try:
        return review_agreement(agreement)
    # Ollama, the model output and the graph raise many unrelated exception types.
    except Exception as error:
        logging.exception("Review workflow failed")
        raise HTTPException(502, REVIEW_FAILED_MESSAGE) from error


# The built-in docs pages load files from a CDN, and this app is local only.
app = FastAPI(docs_url=None, redoc_url=None)


# A plain function runs in a thread pool, so parsing and reviewing do not block
# the event loop.
@app.post("/api/agreements")
def upload_agreement(file: UploadFile):
    filename = file.filename or ""
    extractor = find_text_extractor(filename)
    content = read_within_limit(file)
    agreement = build_agreement(extract_text(content, extractor))
    return {"filename": filename, **run_review(agreement)}


# Mounted last so it does not capture the API routes.
app.mount("/", StaticFiles(directory="static", html=True))
