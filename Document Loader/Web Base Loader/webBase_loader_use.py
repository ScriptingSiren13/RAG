from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import WebBaseLoader


load_dotenv()

model=ChatOpenAI()

prompt=PromptTemplate(
    template="Answer the following question \n{question} from the following text- \n{text}",
    input_variables=['question','text']
)

parser = StrOutputParser()

url="https://en.wikipedia.org/wiki/MacBook_Air"

loader=WebBaseLoader(url)

docs= loader.load()

chain=prompt| model | parser

print(chain.invoke({'question': 'What is the product that we are talking about?', 'text': docs[0].page_content}))

