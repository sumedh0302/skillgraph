from db import run_query

queries = [
    # Candidates
    "CREATE (:Candidate {name:'Sumedh'})",
    "CREATE (:Candidate {name:'Priya'})",
    "CREATE (:Candidate {name:'Rahul'})",
    "CREATE (:Candidate {name:'Anjali'})",
    "CREATE (:Candidate {name:'Rohit'})",

    # Skills
    "CREATE (:Skill {name:'Python'})",
    "CREATE (:Skill {name:'Java'})",
    "CREATE (:Skill {name:'SQL'})",
    "CREATE (:Skill {name:'React'})",
    "CREATE (:Skill {name:'Machine Learning'})",

    # Jobs
    "CREATE (:Job {title:'Backend Developer'})",
    "CREATE (:Job {title:'Frontend Developer'})",
    "CREATE (:Job {title:'Data Engineer'})",
    "CREATE (:Job {title:'Java Developer'})",
    "CREATE (:Job {title:'ML Engineer'})",

    # Company
    "CREATE (:Company {name:'Wexa AI'})",

    # Candidate -> Skill
    "MATCH (c:Candidate {name:'Sumedh'}), (s:Skill {name:'Python'}) CREATE (c)-[:HAS_SKILL]->(s)",
    "MATCH (c:Candidate {name:'Sumedh'}), (s:Skill {name:'SQL'}) CREATE (c)-[:HAS_SKILL]->(s)",

    "MATCH (c:Candidate {name:'Priya'}), (s:Skill {name:'React'}) CREATE (c)-[:HAS_SKILL]->(s)",

    "MATCH (c:Candidate {name:'Rahul'}), (s:Skill {name:'Java'}) CREATE (c)-[:HAS_SKILL]->(s)",

    "MATCH (c:Candidate {name:'Anjali'}), (s:Skill {name:'Machine Learning'}) CREATE (c)-[:HAS_SKILL]->(s)",

    "MATCH (c:Candidate {name:'Rohit'}), (s:Skill {name:'Python'}) CREATE (c)-[:HAS_SKILL]->(s)",
    "MATCH (c:Candidate {name:'Rohit'}), (s:Skill {name:'React'}) CREATE (c)-[:HAS_SKILL]->(s)",

    # Job -> Skill
    "MATCH (j:Job {title:'Backend Developer'}), (s:Skill {name:'Python'}) CREATE (j)-[:REQUIRES]->(s)",
    "MATCH (j:Job {title:'Backend Developer'}), (s:Skill {name:'SQL'}) CREATE (j)-[:REQUIRES]->(s)",

    "MATCH (j:Job {title:'Frontend Developer'}), (s:Skill {name:'React'}) CREATE (j)-[:REQUIRES]->(s)",

    "MATCH (j:Job {title:'Java Developer'}), (s:Skill {name:'Java'}) CREATE (j)-[:REQUIRES]->(s)",

    "MATCH (j:Job {title:'Data Engineer'}), (s:Skill {name:'SQL'}) CREATE (j)-[:REQUIRES]->(s)",

    "MATCH (j:Job {title:'ML Engineer'}), (s:Skill {name:'Machine Learning'}) CREATE (j)-[:REQUIRES]->(s)",

    # Jobs posted by company
    "MATCH (j:Job {title:'Backend Developer'}), (co:Company {name:'Wexa AI'}) CREATE (j)-[:POSTED_BY]->(co)",
    "MATCH (j:Job {title:'Frontend Developer'}), (co:Company {name:'Wexa AI'}) CREATE (j)-[:POSTED_BY]->(co)",
    "MATCH (j:Job {title:'Data Engineer'}), (co:Company {name:'Wexa AI'}) CREATE (j)-[:POSTED_BY]->(co)",
    "MATCH (j:Job {title:'Java Developer'}), (co:Company {name:'Wexa AI'}) CREATE (j)-[:POSTED_BY]->(co)",
    "MATCH (j:Job {title:'ML Engineer'}), (co:Company {name:'Wexa AI'}) CREATE (j)-[:POSTED_BY]->(co)"
]

for q in queries:
    run_query(q)

print("Seed data inserted successfully!")