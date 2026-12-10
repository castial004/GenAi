from langchain_community.document_loaders import WebBaseLoader
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()
parser = StrOutputParser()
model = ChatGroq(model='openai/gpt-oss-20b')
loader = WebBaseLoader("https://www.geeksforgeeks.org/devops/docker-tutorial/")
prompt = PromptTemplate(template="can you summarize this {document}",input_variables=['document'])
docs = loader.load()
doc=docs[0].page_content
chain = prompt|model|parser
print(chain.invoke({'document':doc}))

