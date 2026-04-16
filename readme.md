# Claim Processing Pipeline using FastAPI + LangGraph

## Overview

This project implements a multi-agent AI pipeline to process medical claim PDFs using FastAPI and LangGraph.

The system:

* Accepts a PDF file
* Segregates document pages into categories
* Routes relevant pages to specialized agents
* Extracts structured information
* Returns a clean JSON response


## Architecture

START → Segregator Agent → (ID Agent, Discharge Agent, Bill Agent) → Aggregator → END

### Components:

* **Segregator Agent**

  * Classifies each page into document types
  * Routes pages to respective agents

* **ID Agent**

  * Extracts patient identity details

* **Discharge Summary Agent**

  * Extracts diagnosis, admission & discharge details

* **Itemized Bill Agent**

  * Extracts items and calculates total cost

* **Aggregator**

  * Combines outputs into final JSON


## Tech Stack

* FastAPI
* LangGraph
* LangChain
* Groq (LLM)
* PyMuPDF
* Tesseract OCR

## Key Features

* Handles scanned/image-based PDFs using OCR
* Multi-agent orchestration using LangGraph
* Robust classification with normalization
* JSON output enforcement and cleaning
* Rate limit handling with retries and throttling
* Fallback logic for noisy OCR scenarios


## API Endpoint

### POST /api/process

#### Input:

* claim_id (string)
* file (PDF)

#### Output:

```json
{
  "claim_id": "1",
  "id_data": {...},
  "discharge": {...},
  "bill": {...}
}
```

## ▶️ Running the Project

```bash
python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt

python -m uvicorn app.main:app --reload
```

Open:
http://127.0.0.1:8000/docs


##  Challenges & Solutions

| Challenge               | Solution                    |
| ----------------------- | --------------------------- |
| Scanned PDF (no text)   | Integrated Tesseract OCR    |
| LLM inconsistent output | Enforced strict JSON format |
| Rate limits             | Added retry + delay         |
| Noisy OCR data          | Added regex + fallback      |
| Dynamic categories      | Normalization mapping       |


##  Future Improvements

* Use vision-based models for better OCR accuracy
* Batch classification for efficiency
* Add database storage
* Add UI dashboard



