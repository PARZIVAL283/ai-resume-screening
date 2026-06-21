import pandas as pd
from engine import ResumeScreeningEngine

# Load datasets
resumes = pd.read_csv("../data/Resume_Dataset/Resume.csv")
jobs = pd.read_csv("../data/job_description_Dataset/job_descriptions.csv")

# Select one job (example: first row)
job = jobs.iloc[0]

job_text = str(job["Job Description"])

engine = ResumeScreeningEngine(job_text)

results = []

# Test first 100 resumes
for _, resume in resumes.head(100).iterrows():

    resume_text = str(resume["Resume_str"])

    result = engine.analyze_resume(resume_text)
    print(result.keys())

    results.append({
        "Resume_ID": resume["ID"],
        "Category": resume["Category"],
        "Final_Score": result["score"],
        "TFIDF": result["tfidf"],
        "Semantic": result["semantic"]
    })

# Convert to DataFrame
results_df = pd.DataFrame(results)

# Sort by score
results_df = results_df.sort_values(
    by="Final_Score",
    ascending=False
)

# Save results
results_df.to_csv(
    "../results/job1_rankings.csv",
    index=False
)

print("Experiment completed!")