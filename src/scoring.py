def calculate_skill_match(resume_skills, job_skills):
    if not job_skills:
        return 0.0

    matched_skills = set(resume_skills) & set(job_skills)
    match_score = (len(matched_skills) / len(job_skills)) * 100
    return round(match_score, 2)