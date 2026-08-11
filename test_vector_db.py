from loaders.pdf_loader import PDFLoader
from services.vector_db import VectorDB

PDF_PATH = r"C:\Users\SWATHI\raggg\data\resume-1.pdf"

# Load PDF
docs = PDFLoader.load_pdf(PDF_PATH)

print("Number of documents:", len(docs))

# Create vector database
db = VectorDB.create(docs)

print("Database Created Successfully")

# Test retrieval
retriever = db.as_retriever(search_kwargs={"k": 3})

results = retriever.invoke("Who is Swathi B M?")

print("\n========== RETRIEVED INFORMATION ==========")

for i, doc in enumerate(results):
    print(f"\n--- Document {i + 1} ---")
    print(doc.page_content)