# scoring.py
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from typing import Dict, List, Any
import config
from utils import setup_logger

logger = setup_logger(__name__)

class InterviewScorer:
    def __init__(self, nlp_model, embedding_model):
        self.nlp = nlp_model
        self.embedding_model = embedding_model

    def calculate_scores(self, transcript: str, question: str) -> Dict[str, float]:
        """Score the answer on multiple dimensions."""
        scores = {}
        
        # 1. Communication
        sentences = [s.strip() for s in transcript.split('.') if s.strip()]
        avg_sentence_length = np.mean([len(s.split()) for s in sentences]) if sentences else 0
        scores['communication'] = min(1.0, max(0.3, 1 - abs(avg_sentence_length - 15) / 30))
        
        # 2. Technical Relevance
        question_words = set(question.lower().split())
        answer_words = set(transcript.lower().split())
        overlap = len(question_words & answer_words)
        scores['technical_relevance'] = min(1.0, overlap / max(len(question_words), 1))
        
        # 3. Confidence
        filler_count = sum(transcript.lower().count(word) for word in config.FILLER_WORDS)
        word_count = len(transcript.split())
        scores['confidence'] = max(0.3, 1 - (filler_count / max(word_count, 1)) * 10)
        
        # 4. Clarity
        doc = self.nlp(transcript)
        tokens = [token for token in doc if token.is_alpha]
        unique_words = len(set([t.text.lower() for t in tokens]))
        total_words = len(tokens)
        lexical_diversity = unique_words / max(total_words, 1)
        scores['clarity'] = min(1.0, lexical_diversity * 1.5)
        
        # 5. Overall Quality (Weighted)
        scores['overall_quality'] = sum(
            scores[k] * config.SCORING_WEIGHTS[k] for k in config.SCORING_WEIGHTS
        )
        
        return {k: round(v, 2) for k, v in scores.items()}

    def extract_skills(self, text: str) -> List[str]:
        """Extract skills using keyword matching and NER."""
        text_lower = text.lower()
        skills = []
        
        # Keyword match
        for skill in config.COMMON_SKILLS:
            if skill in text_lower:
                skills.append(skill)
        
        # NER extraction
        doc = self.nlp(text)
        for ent in doc.ents:
            if ent.label_ in ['ORG', 'PRODUCT', 'LANGUAGE']:
                candidate = ent.text.lower()
                if len(candidate) > 2 and candidate not in skills:
                    skills.append(candidate)
        
        return list(set(skills))[:15]

    def calculate_similarity(self, resume_skills: List[str], answer_skills: List[str]) -> float:
        if not resume_skills or not answer_skills:
            return 0.0
        
        resume_text = " ".join(resume_skills)
        answer_text = " ".join(answer_skills)
        
        embeddings = self.embedding_model.encode([resume_text, answer_text])
        similarity = cosine_similarity([embeddings[0]], [embeddings[1]])[0][0]
        return round(float(similarity), 2)

    def generate_summary(self, scores: Dict, similarity: float, 
                        skills_resume: List[str], skills_answer: List[str]) -> List[str]:
        summary = []
        
        overall = scores['overall_quality']
        status = "Excellent" if overall >= 0.8 else "Good" if overall >= 0.6 else "Needs improvement"
        summary.append(f"{status} performance (Score: {overall:.2f}/1.0)")
        
        strong_areas = [k for k, v in scores.items() if v >= 0.7 and k != 'overall_quality']
        if strong_areas:
            summary.append(f"Strong areas: {', '.join(strong_areas)}")
            
        if similarity >= 0.7:
            summary.append(f"Strong alignment with resume (Similarity: {similarity})")
        
        common_skills = set(skills_resume) & set(skills_answer)
        if common_skills:
            summary.append(f"Demonstrated {len(common_skills)} resume skills: {', '.join(list(common_skills)[:5])}")
            
        return summary