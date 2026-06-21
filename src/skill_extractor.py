SKILLS = [
    "python",
    "java",
    "c++",
    "sql",
    "machine learning",
    "data analysis",
    "tensorflow",
    "pandas",
    "numpy",
    "javascript",
    "html",
    "css",
    "react",
    "nodejs"
]

def extract_skills(text):
    text = text.lower()
    found_skills = []
    for skill in SKILLS:
        if skill in text:
            found_skills.append(skill)
    return found_skills