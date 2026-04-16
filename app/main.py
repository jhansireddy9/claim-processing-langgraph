from fastapi import FastAPI, UploadFile, File
from app.graph.workflow import graph
from app.utils.pdf import extract_pages

app = FastAPI()

@app.post("/api/process")
async def process_claim(claim_id: str, file: UploadFile = File(...)):
    
    content = await file.read()
    pages = extract_pages(content)

    result = graph.invoke({
        "claim_id": claim_id,
        "pages": pages
    })

    return result["final_output"]