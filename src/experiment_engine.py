import pandas as pd
from engine import ResumeScreeningEngine

class ExperimentEngine:

    def __init__(self, resume_df, job_text):

        self.resume_df = resume_df
        self.engine = ResumeScreeningEngine(job_text)

    def run_category_experiment(self, sample_size=100):

        sample = self.resume_df.sample(sample_size)

        results = []

        for _, row in sample.iterrows():

            resume_text = row['Resume_str']
            true_category = row['Category']

            output = self.engine.analyze_resume(resume_text)

            results.append({
                "Category": true_category,
                "Score": output["score"]
            })

        return pd.DataFrame(results)

    def category_analysis(self, df):

        return df.groupby("Category")["Score"].mean().sort_values(ascending=False)