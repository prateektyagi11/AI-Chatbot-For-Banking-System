# AI Banking Support Chatbot (RAG)

## Objective
Build and deploy an AI-powered Banking Support Chatbot capable of answering banking-related queries using Retrieval-Augmented Generation (RAG).

## Features
- Conversational chatbot
- Context-aware responses
- Banking FAQ support
- Vector database retrieval
- PDF/TXT ingestion
- Session conversation flow

## Tech Stack
- FastAPI
- ChromaDB
- LangChain
- Sentence Transformers
- Groq API
- HTML/CSS/JavaScript

## APIs
GET /health  
POST /chat  
POST /upload  

## Architecture

User
↓
Frontend
↓
FastAPI
↓
Retriever
↓
ChromaDB
↓
LLM
↓
Response

## Run

pip install -r requirements.txt

uvicorn main:app --reload