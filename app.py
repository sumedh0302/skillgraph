from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from db import run_query

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "SkillGraph Backend Running"}

@app.get("/jobs/{candidate_name}")
def jobs(candidate_name: str):
    query = """
    MATCH (c:Candidate {name:$name})-[:HAS_SKILL]->(s:Skill)<-[:REQUIRES]-(j:Job)
    RETURN j.title AS job, collect(s.name) AS matchedSkills
    """

    return run_query(query, {"name": candidate_name})