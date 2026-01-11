from fastapi import APIRouter

router = APIRouter()

@router.post("/start-interview")
def start_interview():
    return {"message": "Interview started"}

@router.post("/submit-answer")
def submit_answer():
    return {"message": "Answer received"}

@router.get("/get-feedback")
def get_feedback():
    return {"message": "Feedback generated"}

@router.post("/end-interview")
def end_interview():
    return {"message": "Interview ended"}
