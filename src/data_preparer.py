import pandas as pd

class DataPreparer:

    def __init__(self, resume_path, job_path):

        self.resume_df = pd.read_csv(resume_path)
        self.job_df = pd.read_csv(job_path)

    def get_resumes(self):

        df = self.resume_df[['ID', 'Resume_str', 'Category']]

        df = df.dropna()

        return df

    def get_jobs(self):

        df = self.job_df[
            ['Job Title', 'Job Description', 'skills']
        ]

        df = df.dropna()

        return df
    