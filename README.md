# UniGuide – Academic Advisor Agent

UniGuide is a small Streamlit academic-advising assistant built with Groq, Python tools, and a manually implemented Retrieval-Augmented Generation (RAG) pipeline.

## Features

- Streamlit chat interface with conversation history.
- Groq LLM integration using the OpenAI-compatible Chat Completions API.
- Two function-calling tools: `search_university_docs` and `calculate_gpa`.
- DOCX text extraction and section-aware chunking.
- Local embeddings using `all-MiniLM-L6-v2`.
- NumPy cosine-similarity retrieval.
- JSON vector store with document and section metadata.
- Upload and index a university DOCX document.

## Project structure

```text
uniguide/
├── app.py
├── agent.py
├── config.py
├── tools.py
├── rag/
│   ├── document_loader.py
│   ├── chunking.py
│   ├── embeddings.py
│   └── retrieval.py
├── data/
│   └── UniGuide_Computer_Science_Student_Guide_Sample.docx
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

Python 3.10 or newer is required.

1. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   ```

   Windows:

   ```bash
   venv\Scripts\activate
   ```

   macOS/Linux:

   ```bash
   source venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and add your Groq API key:

   ```env
   API_KEY=your_groq_api_key
   API_BASE_URL=https://api.groq.com/openai/v1
   MODEL=openai/gpt-oss-20b
   ```

4. Run the application:

   ```bash
   streamlit run app.py
   ```

The first run downloads the local embedding model and creates `data/vector_store.json` from the supplied sample guide. The generated vector store is ignored by Git.

## Tools

- `search_university_docs(query)`: retrieves the most relevant document chunks.
- `calculate_gpa(courses)`: calculates weighted GPA using grade points and credits.

## Demonstration

The following examples demonstrate how UniGuide selects and executes tools and how its RAG pipeline retrieves relevant information.

### 1. Tool Calling

- **General question:** Ask "Hello, how can you help me?" The agent responds directly without executing a tool.
- **GPA calculation:** Ask "Calculate my GPA for two courses: 3 credits with 3.7 and 3 credits with 3.0." The LLM selects `calculate_gpa`, which performs the weighted GPA calculation and returns **3.35**.
- **University information:** Ask "What is the minimum attendance requirement?" The LLM selects `search_university_docs` to retrieve relevant information from the university guide.

### 2. RAG Retrieval Process

When a document-related question is received, UniGuide:

1. Extracts text from the uploaded DOCX document.
2. Splits the text into smaller, section-aware chunks.
3. Generates embeddings using `all-MiniLM-L6-v2`.
4. Compares the question embedding with stored chunk embeddings using cosine similarity.
5. Retrieves the top 3 relevant chunks.
6. Sends the retrieved context to the LLM to generate a grounded answer with its source.

**Example:** Asking about attendance retrieves the Attendance Policy section, allowing the agent to answer that students must maintain at least **75% attendance** in lectures and practical sessions.

### 3. Handling Missing Information

If the requested information is not found in the retrieved document chunks, the agent should indicate that the guide does not provide sufficient information rather than inventing an answer.

This demonstrates the integration of LLM-based tool calling with a basic Retrieval-Augmented Generation (RAG) pipeline.

## Application Screenshots

The following screenshots demonstrate the main features and functionality of UniGuide.

### 1. Document Upload
Shows how users upload a university guide (DOCX) through the sidebar to build the knowledge base.

![Document Upload](screenshots/document_upload.png)

### 2. RAG-Based Answer with Source
Demonstrates how UniGuide retrieves relevant document chunks and generates an answer grounded in the uploaded university guide, including its source.

![RAG Answer with Source](screenshots/rag_answer.png)

### 3. GPA Calculation
Shows the agent selecting and executing the `calculate_gpa` tool to calculate a student's weighted GPA.

![GPA Calculation](screenshots/gpa_calculation.png)

### 4. Conversation Memory
Demonstrates how UniGuide uses previous messages to remember student information and maintain context throughout a conversation.

![Conversation Memory](screenshots/conversation_memory.png)

## Important notes

- The supplied Northstar University guide is a fictional educational sample.
- University-specific answers must be grounded in the uploaded document.
- If the document does not contain the requested information, the assistant should say so.
- The sample document does not define the complete grading scale or academic standing rules.
- Never commit `.env` or a real API key.
