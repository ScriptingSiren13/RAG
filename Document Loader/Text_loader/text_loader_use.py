from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import TextLoader


load_dotenv()

model=ChatOpenAI()

prompt=PromptTemplate(
    template="Write a summary for the following poem - {poem}",
    input_variables=['poem']
)

parser=StrOutputParser()

loader=TextLoader(r"D:\RAG\Document Loader\Text_loader\sun_poem.txt", encoding='utf-8')

docs=loader.load()

chain=prompt |model | parser

result= chain.invoke({'poem':docs[0].page_content})
print(result)
