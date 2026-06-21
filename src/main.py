from engine import ResumeScreeningEngine
import os

# Read Job Description
with open("../data/job_descriptions/job1.txt", "r", encoding="utf-8") as file:
    job_text = file.read()

# Initialize AI Engine
engine = ResumeScreeningEngine(job_text)

# Folder containing resumes
resume_folder = "../data/Resume_Dataset/Resume.csv"

results = []

# Analyze all resumes
for file_name in os.listdir(resume_folder):

    if file_name.endswith(".txt"):

        path = os.path.join(resume_folder, file_name)

        with open(path, "r", encoding="utf-8") as file:
            resume_text = file.read()

        result = engine.analyze_resume(resume_text)

        results.append((file_name, result))

# Sort candidates by final score
results.sort(key=lambda x: x[1]["Score"], reverse=True)

# Print Results
print("\n===== CANDIDATE RANKINGS =====\n")

for rank, (file_name, result) in enumerate(results, start=1):

    print(f"{rank}. {file_name}")
    print(f"Final Score: {result['Score']}%")
    print(f"TF-IDF Score: {result['TF-IDF']}%")
    print(f"Semantic Score: {result['Semantic']}%")

    print("\nSkills Found:")
    print(result["Skills"])

    print("\nExplanation:")
    for line in result["Explanation"]:
        print("-", line)

    print("\n" + "-" * 50 + "\n")