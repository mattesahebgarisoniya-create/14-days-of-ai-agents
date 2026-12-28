
from pathlib import Path
from pypdf import PdfReader
from bs4 import BeautifulSoup
import requests

from langchain_core.documents import Document


def load_all(folder="data"):
    documents = []

    folder_path = Path(folder)

    for file_path in folder_path.iterdir():

        if file_path.suffix.lower() == ".txt":
            text = file_path.read_text(encoding="utf-8")

            documents.append(
                Document(
                    page_content=text,
                    metadata={"source": str(file_path), "type": "text"}
                )
            )

        elif file_path.suffix.lower() == ".pdf":
            reader = PdfReader(str(file_path))

            for page_number, page in enumerate(reader.pages):
                text = page.extract_text() or ""

                documents.append(
                    Document(
                        page_content=text,
                        metadata={
                            "source": str(file_path),
                            "page": page_number + 1,
                            "type": "pdf"
                        }
                    )
                )

    return documents


def load_web_page(url):
    response = requests.get(
        url,
        timeout=20,
        headers={"User-Agent": "Mozilla/5.0"}
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    for element in soup(["script", "style", "nav", "footer"]):
        element.decompose()

    text = soup.get_text(separator=" ", strip=True)

    return Document(
        page_content=text,
        metadata={"source": url, "type": "web"}
    )
