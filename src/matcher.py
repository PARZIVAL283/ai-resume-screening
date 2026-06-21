#This calculates similarity using TF-IDF + Cosine Similarity.

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_match(resume_text, job_description_text):
    # Create TF-IDF vectorizer
    vectorizer = TfidfVectorizer()
    
    vectors = vectorizer.fit_transform(
            [resume_text, job_description_text]
        )
    
    # Calculate cosine similarity
    similarity = cosine_similarity(
        vectors[0:1], vectors[1:2])[0][0]
    
    return round(similarity * 100, 2)  # Return percentage with 2 decimal places