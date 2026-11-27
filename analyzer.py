
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

def extract_text_from_pdf(pdf_file) -> str:
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + "\n"
    return text

def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r'[^a-zà-ú0-9\s+#]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def calculate_match(resume_text: str, job_description: str) -> dict:
    clean_resume = clean_text(resume_text)
    clean_job = clean_text(job_description)

    if not clean_resume or not clean_job:
        return {"score": 0.0, "missing_keywords": []}

    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform([clean_resume, clean_job])
    
    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    score = round(float(similarity) * 100, 2)

    resume_words = set(clean_resume.split())
    job_words = set(w for w in clean_job.split() if len(w) > 3)
    missing_keywords = sorted(list(job_words - resume_words))

    return {
        "score": score,
        "missing_keywords": missing_keywords[:15]
    }
