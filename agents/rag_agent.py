import os
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# ==========================================
# LOAD ENV VARIABLES
# ==========================================

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY not found in .env file"
    )

os.environ["GOOGLE_API_KEY"] = api_key

# ==========================================
# LOAD GEMINI MODEL
# ==========================================

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

# ==========================================
# LOAD EMBEDDING MODEL
# ==========================================

print("Loading embedding model...")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Embedding model loaded.")

# ==========================================
# BUILD VECTOR DATABASE
# ==========================================

def build_vectorstore(pdf_path):

    print(f"\nLoading PDF: {pdf_path}")

    loader = PyPDFLoader(pdf_path)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(docs)

    print(f"Created {len(chunks)} chunks.")

    vectorstore = FAISS.from_documents(
        chunks,
        embeddings
    )

    print("FAISS vector database ready.")

    return vectorstore


# ==========================================
# RAG AGENT
# ==========================================

def create_rag_agent(pdf_path):

    vectorstore = build_vectorstore(pdf_path)

    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 3}
    )

    prompt = ChatPromptTemplate.from_template(
        """
You are a research assistant.

Answer ONLY using the provided context.

If the answer is not present in the context,
say:

"Not available in document."

Context:
{context}

Question:
{question}
"""
    )

    def rag_agent(question):

        docs = retriever.invoke(question)

        context = "\n\n".join(
            [doc.page_content for doc in docs]
        )

        chain = (
            prompt
            | llm
            | StrOutputParser()
        )

        answer = chain.invoke(
            {
                "context": context,
                "question": question
            }
        )

        return answer

    return rag_agent


# ==========================================
# TESTING
# ==========================================

if __name__ == "__main__":

    pdf_file = input(
        "Enter PDF path: "
    )

    if not os.path.exists(pdf_file):
        print("PDF file not found.")
        exit()

    agent = create_rag_agent(pdf_file)

    print("\n===== RAG AGENT READY =====\n")

    while True:

        question = input(
            "\nAsk a question (type exit to quit): "
        )

        if question.lower() == "exit":
            break

        answer = agent(question)

        print("\nAnswer:\n")
        print(answer)