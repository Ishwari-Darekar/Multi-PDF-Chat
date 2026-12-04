import streamlit as st
from dotenv import load_dotenv
from pypdf import PdfReader
from langchain_text_splitters import CharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from HTMLTempletes import css ,bot_template ,user_template

def get_pdf_text(pdf_docs):
    text=""                                             # initialize the text
    for pdf in pdf_docs:                                # from all pdfs
        pdf_reader =PdfReader(pdf)                      # initialize one pdfReader each pdf 
        for page in pdf_reader.pages:                   # loop through all of the pages through each pdf
            text += page.extract_text()                 # extracted the text
    return text                                     

# Split extracted_text into chunks
def get_text_chunks(text):
    text_splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size = 1000,
        chunk_overlap=200,
        length_function =len
    )
    chunks = text_splitter.split_text(text)
    return chunks

def get_vectorstore(text_chunks):
    #embeddings = OpenAIEmbeddings()
    embeddings = HuggingFaceInstructEmbeddings(model_name="hkunlp/instructor-large")
    vectorstore = FAISS.from_texts(texts=text_chunks, embedding=embeddings)
    return vectorstore


def get_conversation_chain(vectorstore):
    llm = ChatOpenAI()
    memory = ConversationBufferMemory(memory_key='chat_history',return_messages=True)
    conversation_chain = create_retrieval_chain(
        llm=llm,
        retriver= vectorstore.as_retriver(),
        memory = memory
    )
    return conversation_chain


def main():
    load_dotenv()
    st.set_page_config(page_title="Chat with Multiple PDF's",page_icon=":books:")

    st.write(css, unsafe_allow_html=True)



    if "conversation" not in st.session_state:
        st.session_state.conversation = None

    st.header("Chat with multiple PDFs :books:")
    st.text_input("Ask a question about your documents:")

    st.write(user_template.replace("{{MSG}}", "Hello Robot"), unsafe_allow_html=True)
    st.write(bot_template.replace("{{MSG}}", "Hello Human"), unsafe_allow_html=True)

    with st.sidebar:
        st.subheader("Your documents")
        pdf_docs=st.file_uploader("Upload your pdf's hear and click on 'Process' ", accept_multiple_files=True)
        if st.button("Process"):
            with st.spinner("Processing"):

                #get pdf text
                raw_text = get_pdf_text(pdf_docs)
                
                #get text chunks
                text_chunks = get_text_chunks(raw_text)
                st.write(text_chunks)        #

                #create vector store
                vectorstore = get_vectorstore(text_chunks)

                #create conversation chain 
                st.session_state.conversation = get_conversation_chain(vectorstore)


if __name__ == '__main__':
    main()