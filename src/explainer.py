def explain_decision(resume_skills, job_skills, tfidf, semantic):

    matched_skills = list(set(resume_skills) & set(job_skills))
    missing_skills = list(set(job_skills) - set(resume_skills))

    explanation = []

    explanation.append(f"TF-IDF Similarity Score: {tfidf}%")
    explanation.append(f"Semantic Similarity Score: {semantic}%")

    explanation.append(
        f"Matched Skills ({len(matched_skills)}): {', '.join(matched_skills)}"
    )

    if missing_skills:
        explanation.append(
            f"Missing Skills ({len(missing_skills)}): {', '.join(missing_skills)}"
        )

    return explanation