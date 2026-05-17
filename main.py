from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import get_connection
from score import calculate_score
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get('/candidate')
def get_candidates():
    logger.info("Fetching all candidates")
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM candidates")
    results = cursor.fetchall()
    conn.close()
    return {"message" :results}

@app.post("/candidates")
def insert_candidates(name:str,email:str,skills:str,interview_rating:int):
    logger.info(f"Adding new candidate:{name}")
    score =calculate_score(skills,interview_rating)
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO candidates (name,email,skills,hireability_score) VALUES (%s,%s,%s,%s)",
            (name, email, skills, score)
        )
        conn.commit()
        logger.info(f"Candidate {name} added with score {score}")
    except Exception as e:
        logger.error(f"Error adding candidate: {e}")
    conn.close()
    return {"message": "candidates added", "hireability score": score}
   
@app.post("/notes")
def add_note(candidate_id: int, note_text: str):
    logger.info(f"Adding note for candidate {candidate_id}")
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO interview_notes (candidate_id, note_text) VALUES (%s, %s)",
            (candidate_id, note_text)
        )
        conn.commit()
        logger.info(f"Note added for candidate {candidate_id}")
    except Exception as e:
        logger.error(f"Error adding note: {e}")
    conn.close()
    return {"message": "Note added successfully"}


@app.get("/notes/{candidate_id}")
def get_notes(candidate_id: int):
    logger.info(f"Fetching notes for candidate {candidate_id}")
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM interview_notes WHERE candidate_id = %s",
        (candidate_id,)
    )
    results = cursor.fetchall()
    conn.close()
    return {"notes": results}





