from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
from tenacity import retry, wait_fixed, stop_after_attempt

load_dotenv()

llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.1-8b-instant"
)

# 🔥 Retry logic (handles rate limit)
@retry(wait=wait_fixed(5), stop=stop_after_attempt(3))
def safe_llm_call(prompt):
    return llm.invoke(prompt).content


def classify_page(text):
    prompt = f"""
You are a strict document classifier.

Choose ONLY ONE category from:
claim_forms, cheque_or_bank_details, identity_document,
itemized_bill, discharge_summary, prescription,
investigation_report, cash_receipt, other

Rules:
- Return ONLY category name
- No explanation

Text:
{text[:1000]}
"""
    return safe_llm_call(prompt).strip()


def extract_data(text, instruction):
    prompt = f"""
{instruction}

STRICT RULES:
- Return ONLY valid JSON
- No markdown
- No explanation
- No ```json

Text:
{text[:1000]}
"""
    return safe_llm_call(prompt)