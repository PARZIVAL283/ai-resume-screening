import pandas as pd


class DatasetLoader:

    def __init__(self, resume_path, job_path):

        self.resume_df = pd.read_csv(resume_path)
        self.job_df = pd.read_csv(job_path)

    def get_resumes(self):

        return self.resume_df[
            ['ID', 'Resume_str', 'Category']
        ]

    def get_jobs(self):

        return self.job_df[
            [
                'Job Title',
                'Role',
                'Job Description',
                'skills'
            ]
        ]