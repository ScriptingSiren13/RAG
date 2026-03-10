import requests, json
from langchain_core.documents import Document

class APILoader(self, api_url):
    self.api_url=api_url

    def load(self):
        response=requests.get(self.api_url)
        data=response.json

        documents=[]

        for record in data:
            documents.append(
                Document(
                    page_content=record["text"],
                    metadata={"id":record["id"]}
                )
            )
        return documents