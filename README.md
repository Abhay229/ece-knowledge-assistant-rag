
# AI-Powered ECE Knowledge Assistant

A Retrieval-Augmented Generation (RAG) system that allows students to upload Electronics and Communication Engineering documents and ask questions in natural language.

## Problem
Engineering students spend significant time searching through lecture notes, technical manuals, and research papers.

## Solution
This project uses vector embeddings and semantic search to retrieve relevant content from uploaded documents and generate context-aware answers.

## Features
- PDF document ingestion
- Text chunking and embedding generation
- ChromaDB vector storage
- Semantic retrieval
- Natural language question answering
- Streamlit web interface
- FastAPI backend

## Tech Stack
Python, LangChain, ChromaDB, OpenAI, FastAPI, Streamlit

## Future Improvements
- Multi-document collections
- Citation support
- Hybrid search
- Evaluation dashboard

## Project Architecture

User -> Streamlit UI -> FastAPI -> Retriever -> Vector DB -> LLM -> Answer
