from langchain_community.document_loaders import CSVLoader

loader=CSVLoader(file_path=r"D:\RAG\Document Loader\CSV Loader\Social_Network_Ads.csv")

docs=loader.load()

print(len(docs))

print(docs[0])