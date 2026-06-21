# Project Title: AI-Powered Resume Screening and Candidate Ranking System Using NLP

Research Objective:
To improve candidate-job matching accuracy using NLP and machine learning techniques.

Expected Outcome:
An intelligent recruitment assistant capable of ranking candidates based on job requirements.

milestone 1:Environment Setup
Actual Architect:
Resume
    │
    ▼
Text Extraction
    │
    ▼
Preprocessing
    │
    ▼
Skill Extraction
    │
    ▼
TF-IDF Matching
    │
    ▼
Similarity Score
    │
    ▼
Candidate Ranking

module 2:TF-IDF Resume Matching
Resume + Job Description
        ↓
AI Matching Engine
        ↓
Match Score (%)  

Cosine Similarity:

Measures how similar two vectors are.
If:
Similar resumes → score close to 100%
Different resumes → score close to 0%

1st resume1 and job1 got 43.91%

milestone 3:Skill Extraction
In stead of raw text, now we will extract the skills which is most
important for a job.That makes the project start feeling like a real
ATS (Applicant Tracking System).

Resume
↓
TF-IDF
↓
Score

The problem?
The system doesn't actually know what a skill is.
we want the system to recognize the skills

milestone 4:Candidate Ranking Engine
Now we want:
5 Resumes
+
1 Job Description
↓
Rank Candidates
↓
1.Best Candidate
2.Second Best
3.Third Best
...

milestone 5:Hybrid Scoring System
Right now, ranking depends only on TF-IDF similarity.
But suppose Resume B has all required skills while Resume A only shares similar words.
A recruiter would prefer Resume B.
So we'll combine:

Final Score =
70% TF-IDF Score
+
30% Skill Match Score

New system:
Resume
↓
TF-IDF Similarity
↓
Skill Match
↓
Hybrid Score
↓
Ranking
This is a stronger research contribution because I am combining multiple evaluation signals.

milestone 6:Semantic AI

Replace “word matching” with:
meaning-based similarity
This is where real NLP systems start to feel “alive”.
We use sentence embeddings via:
"BERT"

Now your system evaluates candidates using:
1.Lexical similarity
2.Skill overlap
3.Semantic understanding

This is:
multi-layer intelligent candidate ranking system
Expected Improvement

Before: “Similar words” → high score
After: “Same meaning” → high score

Milestone 7: Explainable AI (XAI Layer)

Now I’m going to fix a real-world problem in your system:
❌ Right now your model gives a score
❌ But it cannot explain itself

Milestone 8: System Refactor (PRO LEVEL STEP)
Now we evolve the project into a clean AI engine architecture.

Resume → Parser → Feature Extractor → Scoring Engine → Explainer → Ranking Output

We will create a central class:
"ResumeScreeningEngine"

This will:
1.Control everything
2.Replace messy imports
3.Make your project look like real industry code

Now my methodology becomes:

“We propose a unified AI-driven resume screening engine integrating preprocessing, skill extraction, semantic similarity, and explainable scoring into a single pipeline.”

Milestone 9: Research Evaluation Layer (VERY IMPORTANT)
Now we upgrade your project from:

“AI system that works”
to:
“AI system that proves it works better than baseline methods”

Milestone 10: Research Experiment + Dataset Validation
Step 1 — Dataset Setup
Step 2 — Ground Truth Labels
Step 3 — Run 3 Models:
Model A:
        TF-IDF only
Model B:
        TF-IDF + Skill Matching
Model C:
        Full system (Semantic + Hybrid + Skills)

Step 4 — Metrics for Reporting

new pipeline:
CSV Dataset
↓
Dataset Loader
↓
ResumeScreeningEngine
↓
Ranking System
↓
Evaluation
↓
Graphs
↓
Research Paper

milestone 11:Large-Scale Experiment Runner

100+ resumes
1 job description
↓
Rank all candidates
↓
Save results

Milestone 12: Multi-Job Experiment Engine
FOR each Job Description
    FOR each Resume
        → Score resume
    → Store ranking + stats
END
→ Aggregate results
→ Produce research table
