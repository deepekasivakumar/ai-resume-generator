from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.db.models import User, Resume
from app.schemas.resume import ResumeResponse
from app.api import deps
from app.utils.parser import extract_text
import os

router = APIRouter()

UPLOAD_DIR = "uploads/resumes"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload", response_model=ResumeResponse)
async def upload_resume(
    file: UploadFile = File(...),
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user)
):
    if not file.filename.endswith((".pdf", ".docx")):
        raise HTTPException(status_code=400, detail="Only PDF and DOCX files are supported.")
    
    file_bytes = await file.read()
    parsed_text = extract_text(file_bytes, file.filename)
    
    file_path = os.path.join(UPLOAD_DIR, f"{current_user.id}_{file.filename}")
    with open(file_path, "wb") as f:
        f.write(file_bytes)
        
    resume = Resume(
        user_id=current_user.id,
        file_path=file_path,
        original_filename=file.filename,
        parsed_text=parsed_text
    )
    db.add(resume)
    db.commit()
    db.refresh(resume)
    
    # In a real system, you would trigger the LangGraph AI Planner here asynchronously.
    
    return resume
