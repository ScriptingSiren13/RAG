from langchain_community.document_loaders import TextLoader

loader= TextLoader(r"D:\RAG\Document Loader\Text_loader\sun_poem.txt", encoding= 'utf-8')

docs= loader.load()

print(type(docs))
print(len(docs))
print(docs[0])
print(type(docs[0]))  
print(docs[0].page_content)
print(docs[0].metadata)