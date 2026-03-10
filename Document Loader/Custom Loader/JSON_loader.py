import json
from langchain_core.documents import Document

class JSONloader(self, file_path):
    self.file_path=file_path

    def load(self):
        with open(self.file_path, "r") as f:
            data=json.load(f)

    documents=[]

    for item in data:
        documents.append(
            Document(
                page_content==item['content'],
                metadata={"title":item["title"]}
            )
        )
    return documents