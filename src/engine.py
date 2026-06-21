from preprocess import preprocess_text
from skill_extractor import extract_skills
from matcher import calculate_match
from semantic_matcher import semantic_score
from explainer import explain_decision


class ResumeScreeningEngine:

    def __init__(self, job_text):
        self.job_text = job_text
        self.job_clean = preprocess_text(job_text)
        self.job_skills = extract_skills(job_text)

    def analyze_resume(self, resume_text):
        resume_clean = preprocess_text(resume_text)
        resume_skills = extract_skills(resume_text)

        tfidf = calculate_match(resume_clean, self.job_clean)
        semantic = semantic_score(resume_clean, self.job_clean)

        # explicitly compute skill overlap score
        skill_score = (
            len(set(resume_skills) & set(self.job_skills))
            / max(1, len(self.job_skills))
        ) * 100

        print(
            f"TFIDF={tfidf:.2f} | Semantic={semantic:.2f}"
        )

        explanation = explain_decision(
            resume_skills,
            self.job_skills,
            tfidf,
            semantic
        )

        final_score = (
            0.4 * tfidf +
            0.3 * semantic +
            0.3 * skill_score
            
        )

        return {
            "score": round(final_score, 2),
            "tfidf": round(tfidf, 2),
            "semantic": round(semantic, 2),
            "skill_score": round(skill_score, 2),
            "skills": resume_skills,
            "explanation": explanation
        }