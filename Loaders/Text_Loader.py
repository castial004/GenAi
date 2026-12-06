from langchain_community.document_loaders import TextLoader
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()
loader = TextLoader('Loaders/valorant_lore.txt',encoding='utf-8')
content = loader.load()
parser = StrOutputParser()
model = ChatGroq(model='openai/gpt-oss-20b')
prompt = PromptTemplate(
    template="write a summary about {content}.",
    input_variables=["content"]
)
seq_chain = RunnableSequence(prompt,model,parser)
result = seq_chain.invoke({'content':content[0].page_content})
print(result)