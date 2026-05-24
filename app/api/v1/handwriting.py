from fastapi import APIRouter, UploadFile, File, HTTPException, Form
from app.services.ai_brain import generate_answer_with_nexus

router = APIRouter()

@router.post("/extract-text/")
async def extract_text_endpoint(
    file: UploadFile = File(...),
    language: str = Form("Hindi"),
    # NAYA PARAMETER: User ki pasand ke hisaab se jawab ki lambai
    answer_length: str = Form("Full") 
):
    # Allowed file types (Images aur PDF)
    allowed_types = ["image/jpeg", "image/png", "image/jpg", "application/pdf"]
    
    if file.content_type not in allowed_types:
        raise HTTPException(status_code=400, detail="Kripya sirf Image (JPG/PNG) ya PDF file upload karein.")
    
    # File ko read karna
    file_bytes = await file.read()
    
    # File ka MIME type pata karna (e.g., application/pdf ya image/jpeg)
    mime_type = file.content_type 
    
    # Nexus AI Brain ko saara data bhej rahe hain
    # Ab isme 'answer_length' bhi ja raha hai
    ai_answer = generate_answer_with_nexus(
        file_bytes=file_bytes, 
        mime_type=mime_type, 
        language=language, 
        answer_length=answer_length
    )
        
    return {
        "status": "success", 
        "filename": file.filename,
        "nexus_answer": ai_answer
    }