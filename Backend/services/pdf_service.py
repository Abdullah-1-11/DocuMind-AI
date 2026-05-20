from langchain_community.document_loaders import PyPDFLoader
from langchain_classic.text_splitter import RecursiveCharacterTextSplitter
from services.rag_service import vectordb,base_dir

def upload_pdf(content,file_name):
    file_path=f"{base_dir}/Uploads/{file_name}"
    with open(file_path,"wb") as f:
        f.write(content)
    loader=PyPDFLoader(file_path)
    documents=loader.load()
    splitter=RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks=splitter.split_documents(documents)
    for chunk in chunks:
        chunk.metadata={
            "pdf_name":file_name
        }

    vectordb.add_documents(chunks)
    return True