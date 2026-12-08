# Multiple PDFs Chat 📚

A simple **AI-powered PDF question-answering application** built with Python and Streamlit.

Upload multiple PDF files, ask questions about their contents, and get answers based on relevant passages retrieved from those documents. The application uses **Retrieval-Augmented Generation (RAG)**: it searches your documents first, then provides the retrieved information to a language model to help generate an answer.

<img width="959" height="448" alt="image" src="https://github.com/user-attachments/assets/f9ce734b-ff6a-47e2-809f-fe27e782a7af" />


## 1. What Does This Project Do?

Imagine you have class notes, a textbook, and a research paper, and want to ask, “What is supervised learning?” Upload the PDFs and ask your question. The application:

1. Extracts text from the PDFs.
2. Splits the text into smaller, overlapping chunks.
3. Converts each chunk into a numerical representation called an embedding.
4. Stores the embeddings in a searchable FAISS vector store.
5. Retrieves chunks relevant to your question.
6. Sends the question and retrieved context to a Groq-hosted language model.
7. Displays the generated answer in the Streamlit interface.

## 2. Main Features

- **Multiple PDF uploads:** Process several PDFs together.
- **PDF text extraction:** Extract text from PDF pages using `pypdf`.
- **Text chunking:** Split long documents into smaller, overlapping sections.
- **Semantic embeddings:** Represent document text using a Hugging Face sentence-transformer model.
- **Vector search:** Find document chunks similar in meaning to a question using FAISS.
- **AI-generated answers:** Use the Groq API and `openai/gpt-oss-120b`.
- **Chat-style messages:** Display user questions and assistant answers with custom avatars.
- **Math formatting:** Convert common LaTeX math delimiters for display in Markdown.

## 3. Technologies Used

| Technology | What it does in this project |
| --- | --- |
| Python | Main programming language. |
| Streamlit | Provides the interface for uploading PDFs and asking questions. |
| `pypdf` | Reads PDF files and extracts page text. |
| LangChain | Connects document processing, retrieval, prompts, and the language model. |
| Hugging Face Embeddings | Converts document chunks into numerical vectors. |
| Sentence Transformers | Provides the `all-MiniLM-L6-v2` embedding model. |
| FAISS | Stores and searches vectors for relevant document chunks. |
| Groq | Provides API access to the language model used to generate answers. |
| `python-dotenv` | Loads configuration such as the API key from a `.env` file. |

## 4. How the Application Works

The application follows a RAG pipeline:

```text
             UPLOAD PDF FILES
                    |
                    v
          EXTRACT TEXT FROM PDFs
                 (pypdf)
                    |
                    v
             SPLIT INTO CHUNKS
       (1,000 characters, 200 overlap)
                    |
                    v
           CREATE TEXT EMBEDDINGS
    (all-MiniLM-L6-v2 via Hugging Face)
                    |
                    v
           STORE VECTORS IN FAISS
                    |
                    v
             USER ASKS A QUESTION
                    |
                    v
        RETRIEVE RELEVANT DOCUMENT CHUNKS
                    |
                    v
       SEND QUESTION + CONTEXT TO GROQ LLM
                    |
                    v
             GENERATE AN ANSWER
                    |
                    v
              DISPLAY IN STREAMLIT
```

### Step 1: Upload and extract PDF text

The user uploads one or more PDFs through Streamlit's file uploader. The `get_pdf_text()` function uses `PdfReader` to extract text from each page and combines the extracted text.

### Step 2: Split text into chunks

The `get_text_chunks()` function uses LangChain's `CharacterTextSplitter` with these settings:

| Setting | Value | Meaning |
| --- | --- | --- |
| `chunk_size` | 1,000 | Target chunk size in characters. |
| `chunk_overlap` | 200 | Characters shared between neighboring chunks. |
| `separator` | `\n` | Preferred boundary when splitting text. |

Chunks make it possible to retrieve relevant portions rather than pass entire documents to the model. Overlap helps preserve context around chunk boundaries.

### Step 3: Convert chunks into embeddings

The app creates embeddings with the `sentence-transformers/all-MiniLM-L6-v2` model. An embedding is a list of numbers representing text meaning; semantically similar text can have nearby vectors even when it uses different words. The model may be downloaded the first time it is used.

### Step 4: Store embeddings in FAISS

The app creates a FAISS vector store from the text chunks. When a question is asked, the retriever finds relevant chunks to include as context for answer generation.

### Step 5: Generate an answer with Groq

The configured model is `openai/gpt-oss-120b` with `temperature=0`. The retrieval chain combines the retrieved chunks with the question and prompts the model to answer based on the provided context. A temperature of zero encourages more consistent output but does not guarantee correctness.

### Step 6: Display the answer

The answer is displayed using Streamlit's `st.chat_message()` and `st.markdown()`. The interface styling is defined in `HTMLTempletes.py`, and the avatars are stored in the `Image/` directory.

## 5. Installation and Setup


### Create a virtual environment and install dependencies

The repository's `.python-version` currently specifies Python **3.15.2**.

```bash
python -m venv venv
```

Activate the environment:

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

Install the required packages:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Configure the API key

Create a `.env` file in the project root:

```dotenv
GROQ_API_KEY=your_groq_api_key_here
```

Get an API key from the [Groq Console](https://console.groq.com/). Never commit your `.env` file or share your API key publicly; `.env` is listed in `.gitignore`.

### Run the application

```bash
streamlit run app.py
```

Open the local URL printed in your terminal, usually `http://localhost:8501`.

## 6. How to Use the Application

1. Start the application and open it in your browser.
2. In the sidebar, upload one or more PDF files.
3. Click **Process** and wait for processing to finish.
4. Enter a question in the question field.
5. Read the generated answer in the message area.

## 7. Project Structure

```text
Multi-PDF-Chat/
├── app.py
├── HTMLTempletes.py
├── requirements.txt
├── .gitignore
├── .python-version
└── Image/
    ├── user.webp
    └── bot.webp
```

Create `.env` locally for your API key. It is intentionally not part of the tracked project files.



## 8. Current Limitations

- **FAISS runs in memory:** The vector store is not persisted and needs to be recreated after an application restart.
- **Scanned PDFs are not OCR'd:** The current extraction process works with PDFs that contain extractable text.
- **Large PDFs use more resources:** Processing many or large files can increase memory use and processing time.
- **Conversation memory is not connected:** Although a memory object is initialized, it is not passed into the retrieval chain. Earlier questions are not automatically used as context for later answers.
- **No page citations:** Page metadata is not retained for displaying source pages with answers.

## 10. Future Improvements

- Persist FAISS indexes so processed documents can be reused.
- Add OCR support for scanned PDFs.
- Integrate conversation history for contextual follow-up questions.
- Display source PDF names and page numbers with answers.
- Improve memory use when processing large document collections.
- Add support for other document formats.

