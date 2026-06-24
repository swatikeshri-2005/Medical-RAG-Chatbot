import os  # noqa: F401

from langchain_community.document_loaders import PyPDFLoader # type: ignore
from langchain_text_splitters import RecursiveCharacterTextSplitter # type: ignore
from langchain_community.embeddings import HuggingFaceEmbeddings # type: ignore
from langchain_community.vectorstores import FAISS # type: ignore
from langchain_community.llms import Ollama # type: ignore

VECTOR_PATH = "vector_db"

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

llm = Ollama(
    model="llama3",
    temperature=0
)


def build_vector_db(pdf_path):
    loader = PyPDFLoader(pdf_path)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(docs)

    db = FAISS.from_documents(chunks, embeddings)

    db.save_local(VECTOR_PATH)


def ask_question(question):
    try:
        print("Question:", question)

        db = FAISS.load_local(
            VECTOR_PATH,
            embeddings,
            allow_dangerous_deserialization=True
        )

        retriever = db.as_retriever(search_kwargs={"k": 3})

        docs = retriever.invoke(question)

        print("Docs found:", len(docs))

        context = "\n".join(
            [doc.page_content for doc in docs]
        )

        print("Context size:", len(context))

        response = llm.invoke(
            f"""
            Answer the question using the context.

            Context:
            {context}

            Question:
            {question}
            """
        )

        print("Response received")

        return response

    except Exception as e:
        print("ERROR:", str(e))
        raise e