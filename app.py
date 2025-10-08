import streamlit as st
from dotenv import load_dotenv
import os
from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain_google_genai import ChatGoogleGenerativeAI   # ✅ Google LLM

# -------------------- PDF Processing --------------------
def get_pdf_text(pdf_docs):
    text = ""
    for pdf in pdf_docs:
        pdf_reader = PdfReader(pdf)
        for page in pdf_reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
    return text

def get_text_chunks(text):
    text_splitter = RecursiveCharacterTextSplitter(
        separators=["\n\n", "\n", " ", "","."],
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    return text_splitter.split_text(text)

def get_vectorstore(text_chunks):
    embeddings = HuggingFaceEmbeddings(
        model_name=r"C:\Users\mrsok\all-MiniLM-L6-v2"   # local embeddings
    )
    vectorstore = FAISS.from_texts(texts=text_chunks, embedding=embeddings)
    return vectorstore

def get_qa_chain(vectorstore):
    # Google Gemini
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",  
        temperature=0.6,
        max_output_tokens=700
    )

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vectorstore.as_retriever(),
        return_source_documents=True
    )
    return qa_chain

def handle_user_input(user_question):
    if st.session_state.qa_chain:
        response = st.session_state.qa_chain({'query': user_question})
        st.session_state.chat_history.append(("You", user_question))
        st.session_state.chat_history.append(("Bot", response["result"]))
        for speaker, text in st.session_state.chat_history:
            st.write(f"**{speaker}:** {text}")
    else:
        st.warning("Please upload and process your documents first.")

# -------------------- Streamlit UI --------------------
def main():
    load_dotenv()
    os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")  #load API key
    st.set_page_config(page_title="Chat with PDFs :books:")

    if "qa_chain" not in st.session_state:
        st.session_state.qa_chain = None
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    st.header("Chat with your PDFs :books:")

    user_question = st.text_input("Ask a question about your documents:")
    if user_question:
        handle_user_input(user_question)

    with st.sidebar:
        st.subheader("Upload PDFs")
        pdf_docs = st.file_uploader(
            "Upload and click 'Process'",
            accept_multiple_files=True
        )
        if st.button("Process"):
            if pdf_docs:
                with st.spinner("Processing..."): #loop of streamlit
                    raw_text = get_pdf_text(pdf_docs)
                    text_chunks = get_text_chunks(raw_text)
                    vectorstore = get_vectorstore(text_chunks)
                    st.session_state.qa_chain = get_qa_chain(vectorstore)
                    st.success(" Processing complete! Ask your questions.")
            else:
                st.warning("Please upload at least one PDF.")

if __name__ == "__main__":
    main()
