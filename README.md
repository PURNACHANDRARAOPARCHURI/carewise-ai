<<<<<<< HEAD
# carewise-ai
=======
# HealthAssist-AI: Multi-Agent Medical Document Intelligence Platform

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Framework: LangGraph](https://img.shields.io/badge/Orchestration-LangGraph-0284c7.svg)](https://python.langchain.com/docs/langgraph)
[![CNN: DenseNet121](https://img.shields.io/badge/Medical_Image_CNN-DenseNet121-16a34a.svg)](https://pytorch.org/hub/pytorch_vision_densenet/)
[![LLM: Gemini API](https://img.shields.io/badge/Reasoning_LLM-Google_Gemini-7c3aed.svg)](https://ai.google.dev/)
[![Backend: FastAPI](https://img.shields.io/badge/Backend-FastAPI-059669.svg)](https://fastapi.tiangolo.com/)
[![Frontend: Streamlit](https://img.shields.io/badge/Frontend-Streamlit-ff4b4b.svg)](https://streamlit.io/)
[![Database: PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL_pgvector-334155.svg)](https://www.postgresql.org/)

> **IEEE Research Paper & Technical Architecture Specification**  
> *Target Repository:* [github.com/PURNACHANDRARAOPARCHURI/carewise-ai](https://github.com/PURNACHANDRARAOPARCHURI/carewise-ai)

---

## 📐 Enterprise Architecture Diagram (4K Vector Infographic)

Below is the **HealthAssist-AI System Architecture**. You can inspect the interactive high-resolution SVG diagram directly in `assets/architecture_diagram.svg` or open `assets/architecture_diagram_viewer.html` in any browser.

![HealthAssist-AI Architecture Diagram](assets/architecture_diagram.svg)

---

## 🌟 Key Features & Architectural Layers

### 1. User Layer (Streamlit UI)
- **Role-Based Access**: Authentication for Patients, Doctors, Radiologists, and Healthcare Professionals.
- **Multi-Modal Hub**: Upload Medical Reports (PDF/Text) and Radiographic Images (X-Ray, CT, MRI).
- **Interactive AI Assistant**: Real-time consultation, patient history lookup, search, and analytics.

### 2. Backend Layer (FastAPI REST APIs)
- Modular service architecture supporting **Auth**, **Upload**, **OCR**, **Medical Image**, **Chat**, **RAG**, **Analytics**, and **Patient Records**.
- Security features: JWT Token Authentication, Password Hashing (`bcrypt`), and Input Sanitization.

### 3. LangGraph Multi-Agent Orchestration Engine
- **Coordinator Agent**: Receives multi-modal queries and orchestrates parallel agent execution.
- **Document Analysis Agent**: Parses unstructured medical PDF text into standardized clinical sections (*History, Findings, Impression, Lab Results*).
- **Retriever Agent**: Generates dense semantic queries using **BGE Embeddings** to retrieve relevant clinical practice guidelines from the PostgreSQL vector store.
- **Medical Image Analysis Agent (DenseNet121)**: Utilizes a 121-layer Dense Convolutional Network to compute abnormality probabilities (*Pneumonia, Cardiomegaly, Infiltration, Effusion*).
- **Medical Reasoning Agent (Google Gemini LLM)**: Synthesizes text OCR, DenseNet121 image features, and RAG context into coherent clinical reasoning.
- **Response Validation Agent**: Verifies medical evidence against ground truth guidelines, eliminates LLM hallucinations, and formats structured responses with citations.

### 4. Data Processing Pipeline
- **Dual Stream Processing**:
  - *Report Stream*: Document ➔ OCR ➔ Text Cleaning ➔ Section Chunking ➔ BGE Embeddings ➔ PostgreSQL Vector Store ➔ Gemini LLM
  - *Image Stream*: Image ➔ DenseNet121 CNN ➔ Feature Vector Extraction ➔ Disease Probabilities ➔ Medical Reasoning Agent

### 5. Database Layer (PostgreSQL)
- Schema tables: `Users`, `Medical Reports`, `Embeddings`, `Patient History`, `Chat History`, `Analytics Logs`, `Upload Logs`, `Medical Images`, `Predictions`.

---

## 🚀 Quick Start Guide

### Environment Setup

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/PURNACHANDRARAOPARCHURI/carewise-ai.git
   cd carewise-ai
   ```

2. **Configure Environment Variables**:
   Copy `.env.example` to `.env` and verify your Gemini API key:
   ```bash
   cp .env.example .env
   ```
   *`.env` contents:*
   ```env
   GEMINI_API_KEY=your_google_gemini_api_key_here
   DATABASE_URL=sqlite:///./healthassist.db
   ```

3. **Run with Docker Compose** (Recommended):
   ```bash
   docker-compose up --build
   ```
   - **Streamlit Frontend**: [http://localhost:8501](http://localhost:8501)
   - **FastAPI Documentation**: [http://localhost:8000/docs](http://localhost:8000/docs)

4. **Run Locally without Docker**:
   
   *Backend:*
   ```bash
   cd backend
   pip install -r requirements.txt
   python -m app.main
   ```
   
   *Frontend:*
   ```bash
   cd frontend
   pip install -r requirements.txt
   streamlit run app.py
   ```

---

## 📤 Pushing Code to GitHub

To push this complete implementation to your GitHub repository (`https://github.com/PURNACHANDRARAOPARCHURI/carewise-ai`):

```bash
git init
git add .
git commit -m "feat: Initial commit of HealthAssist-AI Multi-Agent platform with 4K Architecture Diagram"
git branch -M main
git remote add origin https://github.com/PURNACHANDRARAOPARCHURI/carewise-ai.git
git push -u origin main
```

---

## 📜 License & Citation

Distributed under the MIT License. Suitable for IEEE research papers, GitHub portfolios, and clinical AI research presentations.
>>>>>>> f22efa6 (feat: HealthAssist-AI Multi-Agent Platform & 4K Architecture Diagram)
