from langchain_groq import ChatGroq
from langchain_core.runnables import RunnableSequence,RunnableBranch,RunnablePassthrough
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
load_dotenv()
model = ChatGroq(model='openai/gpt-oss-20b')
parser = StrOutputParser()
prompt1 = PromptTemplate(template='Create a small report on the {topic}',input_variables=['topic'])
prompt2 = PromptTemplate(template='summarize this {report}',input_variables=['report'])
seq_chain = RunnableSequence(prompt1,model,parser)
conditional_chain = RunnableBranch(
    (lambda x:len(x.split())>500,RunnableSequence(prompt2,model,parser)),
    RunnablePassthrough()
)
final_chain = RunnableSequence(seq_chain,conditional_chain)
response = final_chain.invoke({'topic':'AI'})
print(response)
final_chain.get_graph().print_ascii