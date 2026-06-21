from dataset_loader import DatasetLoader
from multi_job_experiment import MultiJobExperiment
from multi_job_experiment import analyze_results

# Load data
data = DatasetLoader(
    "../data/Resume_Dataset/Resume.csv",
    "../data/job_description_Dataset/job_descriptions.csv"
)

resume_df = data.get_resumes()
job_df = data.get_jobs()

# Run experiment
exp = MultiJobExperiment(resume_df, job_df)

results = exp.run(sample_resumes=100, sample_jobs=10)

print("\nSample Results:")
print(results.head())

# Analysis
analyze_results(results)

results.to_csv("../outputs/experiment_results.csv", index=False)
print("\nSaved results to outputs/experiment_results.csv")