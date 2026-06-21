from dataset_loader import DatasetLoader

loader = DatasetLoader(
    "../data/Resume_Dataset/Resume.csv",
    "../data/job_description_Dataset/job_descriptions.csv"
)

print(loader.get_jobs().head())
print ("Resumes:")
print(loader.get_resumes().head())
print("---------------------------------------")
print("---------------------------------------")
print("Job Descriptions:")

print(loader.get_resumes()['Category'].value_counts())