# from pathlib import Path
# from typing import List, Any
# from langchain_community.document_loaders import PyPDFLoader, TextLoader, CSVLoader
# from langchain_community.document_loaders import Docx2txtLoader
# from langchain_community.document_loaders.excel import UnstructuredExcelLoader
# from langchain_community.document_loaders import JSONLoader
# # Fix 1: Removed invalid 'from langchain_groq import data'

# def load_all_documents(data_dir: str) -> List[Any]:
#     """Load all documents from the specified directory, supporting multiple formats."""
#     data_path = Path(data_dir).resolve()
#     print(f"Loading documents from: {data_path}")
#     documents = []

#     # --- PDF Loading ---
#     pdf_files = list(data_path.glob('**/*.pdf'))
#     print(f"[DEBUG] Found {len(pdf_files)} PDF files: {[str(f) for f in pdf_files]}")

#     for pdf_file in pdf_files:
#         try:
#             loader = PyPDFLoader(str(pdf_file))
#             pages = loader.load()
#             print(f"[DEBUG] Loaded {len(pages)} pages from {pdf_file.name}")
#             documents.extend(pages)
#         except Exception as e:
#             print(f"Error loading {pdf_file.name}: {e}")

#     # --- CSV Loading ---
#     csv_files = list(data_path.glob('**/*.csv'))
#     print(f"[DEBUG] Found {len(csv_files)} CSV files: {[str(f) for f in csv_files]}")

#     for csv_file in csv_files:
#         try:
#             loader_csv = CSVLoader(str(csv_file))
#             rows = loader_csv.load()
#             print(f"[DEBUG] Loaded {len(rows)} rows from {csv_file.name}")
#             documents.extend(rows)
#         except Exception as e:
#             print(f"Error loading {csv_file.name}: {e}")

#     # --- Text File Loading (.txt, .md, .json) ---
#     text_extensions = ['*.txt', '*.md', '*.json']
#     text_files = []
#     for ext in text_extensions:
#         text_files.extend(list(data_path.glob(f'**/{ext}')))
#     print(f"[DEBUG] Found {len(text_files)} text-based files: {[str(f) for f in text_files]}")

#     for txt_file in text_files:
#         try:
#             loader_txt = TextLoader(str(txt_file), encoding='utf-8')
#             content = loader_txt.load()
#             print(f"[DEBUG] Loaded content from {txt_file.name}")
#             documents.extend(content)
#         except Exception as e:
#             print(f"Error loading {txt_file.name}: {e}")

#     # --- Excel Loading ---
#     excel_files = list(data_path.glob('**/*.xlsx'))  # Fix 2: List() → list()
#     print(f"[DEBUG] Found {len(excel_files)} Excel files: {[str(f) for f in excel_files]}")

#     for excel_file in excel_files:
#         try:
#             loader_excel = UnstructuredExcelLoader(str(excel_file))
#             sheets = loader_excel.load()
#             print(f"[DEBUG] Loaded {len(sheets)} sheets from {excel_file.name}")
#             documents.extend(sheets)
#         except Exception as e:
#             print(f"Error loading {excel_file.name}: {e}")

#     return documents


from pathlib import Path
from typing import List
from langchain_core.documents import Document

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    CSVLoader,
    Docx2txtLoader,
    JSONLoader
)
from langchain_community.document_loaders.excel import UnstructuredExcelLoader


def load_all_documents(data_dir: str) -> List[Document]:
    """Load all documents recursively from a directory (PDF, CSV, TXT, MD, JSON, DOCX, XLSX)."""

    data_path = Path(data_dir).resolve()
    print(f"[INFO] Loading documents from: {data_path}")

    documents: List[Document] = []

    # --- PDF ---
    for file in data_path.glob("**/*.pdf"):
        try:
            loader = PyPDFLoader(str(file))
            docs = loader.load()
            print(f"[PDF] {file.name} → {len(docs)} pages")
            documents.extend(docs)
        except Exception as e:
            print(f"[ERROR] PDF {file.name}: {e}")

    # --- CSV ---
    for file in data_path.glob("**/*.csv"):
        try:
            loader = CSVLoader(str(file))
            docs = loader.load()
            print(f"[CSV] {file.name} → {len(docs)} rows")
            documents.extend(docs)
        except Exception as e:
            print(f"[ERROR] CSV {file.name}: {e}")

    # --- TEXT (.txt, .md) ---
    for ext in ["*.txt", "*.md"]:
        for file in data_path.glob(f"**/{ext}"):
            try:
                loader = TextLoader(str(file), encoding="utf-8")
                docs = loader.load()
                print(f"[TEXT] {file.name}")
                documents.extend(docs)
            except Exception as e:
                print(f"[ERROR] TEXT {file.name}: {e}")

    # --- JSON ---
    for file in data_path.glob("**/*.json"):
        try:
            loader = JSONLoader(
                file_path=str(file),
                jq_schema=".",   
                text_content=False
            )
            docs = loader.load()
            print(f"[JSON] {file.name}")
            documents.extend(docs)
        except Exception as e:
            print(f"[ERROR] JSON {file.name}: {e}")

    # --- DOCX ---
    for file in data_path.glob("**/*.docx"):
        try:
            loader = Docx2txtLoader(str(file))
            docs = loader.load()
            print(f"[DOCX] {file.name}")
            documents.extend(docs)
        except Exception as e:
            print(f"[ERROR] DOCX {file.name}: {e}")

    # --- EXCEL ---
    for file in data_path.glob("**/*.xlsx"):
        try:
            loader = UnstructuredExcelLoader(str(file))
            docs = loader.load()
            print(f"[EXCEL] {file.name}")
            documents.extend(docs)
        except Exception as e:
            print(f"[ERROR] EXCEL {file.name}: {e}")

    print(f"\n✅ Total documents loaded: {len(documents)}")

    return documents