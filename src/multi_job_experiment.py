import pandas as pd
from engine import ResumeScreeningEngine

class MultiJobExperiment:

    def __init__(self, resume_df, job_df):

        self.resume_df = resume_df
        self.job_df = job_df

    def run(self, sample_resumes=100, sample_jobs=5):

        resume_sample = self.resume_df.sample(sample_resumes)
        job_sample = self.job_df.sample(sample_jobs)

        all_results = []

        for _, job in job_sample.iterrows():

            job_title = job['Job Title']
            job_text = job['Job Description']

            print(f"\nRunning Job: {job_title}")

            engine = ResumeScreeningEngine(job_text)

            job_results = []

            for _, resume in resume_sample.iterrows():

                result = engine.analyze_resume(resume['Resume_str'])

                job_results.append({
                    "Job": job_title,
                    "Category": resume['Category'],
                    "Score": result['score']
                })

            all_results.extend(job_results)

        return pd.DataFrame(all_results)
    
def analyze_results(df):

    print("\n===== OVERALL CATEGORY PERFORMANCE =====\n")

    category_stats = df.groupby("Category")["Score"].mean().sort_values(ascending=False)

    print(category_stats)

    print("\n===== JOB-WISE PERFORMANCE =====\n")

    job_stats = df.groupby("Job")["Score"].mean().sort_values(ascending=False)

    print(job_stats)