from langchain_groq import ChatGroq
from langchain_core.runnables import RunnableSequence,RunnableParallel,RunnablePassthrough
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
load_dotenv()
model = ChatGroq(model='openai/gpt-oss-20b')
parser = StrOutputParser()
prompt1 = PromptTemplate(template='write a small joke about the {topic}',input_variables=['topic'])
prompt2 = PromptTemplate(template='Explain the following {joke}',input_variables=['joke'])

seq_chain = RunnableSequence(prompt1,model,parser)
parallel_chain = RunnableParallel({
    'explaination': RunnableSequence(prompt2,model,parser),
    'joke':RunnablePassthrough()
})

chain = RunnableSequence(seq_chain,parallel_chain)
response = chain.invoke({'topic':'AI'})
print(response['joke'])
print()
print(response['explaination'])

chain.get_graph().print_ascii()
# parallel_chain.get_graph().print_ascii()