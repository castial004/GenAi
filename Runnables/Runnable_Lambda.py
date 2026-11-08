from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.runnables import RunnableLambda,RunnableParallel,RunnablePassthrough,RunnableSequence
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
def word_count(s):
    return len(s.split())

load_dotenv()
parser = StrOutputParser()
model = ChatGroq(model='openai/gpt-oss-20b')
prompt = PromptTemplate(template='create a joke on the {topic}',input_variables=['topic'])
seq_chain = RunnableSequence(prompt,model,parser)

parallel_chain = RunnableParallel({
    'joke':RunnablePassthrough(),
    'length':RunnableLambda(word_count)
})

final_chain = RunnableSequence(seq_chain,parallel_chain)
response = final_chain.invoke({'topic':'AI'})
print(response)
final_chain.get_graph().print_ascii()
