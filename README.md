
# Secure Document Summarization Tool

Cross-platform AI-powered summarization tool for confidential documents with encryption and secure vector storage.

## Features
- Summarizes text content from confidential documents
- Uses RAG for context-aware summaries
- Encrypts vector storage for security
- Deployable on Kubernetes with Splunk monitoring

## Quickstart
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

## Docker
```bash
docker build -t secure-doc-summarizer .
docker run -p 8000:8000 secure-doc-summarizer
```
