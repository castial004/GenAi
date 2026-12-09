from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader
loader = DirectoryLoader(
    path='Loaders/Materials',
    glob='*.pdf',
    loader_cls=PyPDFLoader
)

for doc in loader.lazy_load():
    print(doc.page_content)