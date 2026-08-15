SkillGraph — AI-Powered Skill & Career Network

A web application that helps users discover career paths, missing skills, learning resources, and job matches using a graph database.

Why this is a great graph database project

Relational databases can store users, skills, jobs, and courses, but answering questions like “What should I learn next to become a Data Engineer?” requires many joins and recursive logic.

A graph database naturally models these connections and enables multi-hop traversal.

Example traversal:

User → HAS_SKILL → Skill → PREREQUISITE_OF → Skill → REQUIRED_FOR → Job

Graph data model
Nodes

User

name, experience

Skill

name, category

Job

title, company

Course

title, platform

Relationships

(User)-[:HAS_SKILL]->(Skill)

(Skill)-[:PREREQUISITE_OF]->(Skill)

(Job)-[:REQUIRES]->(Skill)

(Course)-[:TEACHES]->(Skill)

Example graph

Python -[:PREREQUISITE_OF]-> SQL

SQL -[:PREREQUISITE_OF]-> Data Modeling

Data Modeling -[:PREREQUISITE_OF]-> ETL

ETL -[:PREREQUISITE_OF]-> Spark

Spark -[:REQUIRED_FOR]-> Data Engineer

Alice -[:HAS_SKILL]-> Python

The app can infer Alice’s next learning steps automatically.

Features
For users

Add current skills

View recommended next skills

See career paths

Get matching jobs

Get recommended courses

For recruiters

Search candidates by connected skill sets

Find candidates who are 2–3 skills away from a role

Cypher queries
Find missing skills for a target job
MATCH (u:User {name:$name})-[:HAS_SKILL]->(s:Skill)
WITH collect(s) AS userSkills
MATCH (j:Job {title:$job})-[:REQUIRES]->(req:Skill)
WHERE NOT req IN userSkills
RETURN req.name AS missingSkill;
Multi-hop learning path (3 hops)
MATCH p=(u:User {name:$name})-[:HAS_SKILL]->(:Skill)
          -[:PREREQUISITE_OF*1..3]->(target:Skill)
RETURN DISTINCT target.name;
Recommend courses
MATCH (u:User {name:$name})-[:HAS_SKILL]->(s:Skill)
MATCH (s)-[:PREREQUISITE_OF]->(next:Skill)
MATCH (c:Course)-[:TEACHES]->(next)
RETURN next.name, c.title;
Tech stack

Backend: Python + Flask

Database: CognoDB (Neo4j driver)

Frontend: HTML/CSS/JavaScript

Deployment: Render

Why this will score well

It satisfies all Wexa requirements:

Thoughtful graph model

Multiple node and relationship types

Seed data

Parameterized Cypher queries

Multi-hop traversal

A query that is awkward in SQL

A practical web application with clear UI/UX
