import logging

from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from services.resume_parser import extract_text
from services.skill_extractor import extract_skills
from services.matcher import compute_match

logger = logging.getLogger("resume_screener")
router = APIRouter()

@router.post("/analyze")
async def analyze(file: UploadFile = File(...), job_description: str = Form(...)):
    logger.info("Received analyze request: file=%s, job_description_length=%d", file.filename, len(job_description))

    try:
        resume_text = extract_text(file)
        logger.info("Extracted resume text length=%d", len(resume_text))

        resume_skills = extract_skills(resume_text)
        jd_skills = extract_skills(job_description)

        logger.info("Extracted resume skills=%s", resume_skills)
        logger.info("Extracted job description skills=%s", jd_skills)

        result = compute_match(resume_skills, jd_skills)
        logger.info("Match result=%s", result)
        return result
    except Exception:
        logger.exception("Analyze request failed for file=%s", file.filename)
        raise HTTPException(status_code=500, detail="Internal server error")