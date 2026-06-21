import pandas as pd

resume_df = pd.read_csv("../data/Resume_Dataset/Resume.csv")
job_df = pd.read_csv("../data/job_description_Dataset/job_descriptions.csv")

#checking the columns of the datasets
print("Resume Columns:")
print(resume_df.columns.tolist())

print("\nJob Columns:")
print(job_df.columns.tolist())

print(resume_df['Category'].value_counts())