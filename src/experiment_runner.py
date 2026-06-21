import pandas as pd
from dataset_loader import DatasetLoader
from experiment_engine import ExperimentEngine

# Load dataset
data = DatasetLoader(
    "../data/Resume_Dataset/Resume.csv",
    "../data/job_description_Dataset/job_descriptions.csv"
)

resume_df = data.get_resumes()

# Pick ONE job for experiment (Data Scientist example)
job_text = """
Python Machine Learning SQL Data Analysis Statistics Data Modeling
"""

# Initialize experiment engine
exp = ExperimentEngine(resume_df, job_text)

# Run experiment
df_results = exp.run_category_experiment(sample_size=200)

print("\nSample Results:")
print(df_results.head())

print("\nCategory-wise Average Scores:")
print(exp.category_analysis(df_results))