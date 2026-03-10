from langchain_community.document_loaders import PyPDFLoader

loader=PyPDFLoader(r"D:\RAG\Document Loader\PyPDF Loader\dl-curriculum.pdf")

docs=loader.load()

print(len(docs))

print(docs[0].metadata)

print(docs[0].page_content)