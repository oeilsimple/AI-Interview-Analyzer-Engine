# config.py
from typing import Dict, List

# Model Names
WHISPER_MODEL_SIZE = "base"
TRANSFORMER_MODEL = "all-MiniLM-L6-v2"
SPACY_MODEL = "en_core_web_sm"

# Scoring Weights
SCORING_WEIGHTS: Dict[str, float] = {
    'communication': 0.25,
    'technical_relevance': 0.30,
    'confidence': 0.20,
    'clarity': 0.25
}

# Skill Keywords
COMMON_SKILLS: List[str] = [
    'python', 'java', 'javascript', 'c++', 'sql', 'react', 'node',
    'machine learning', 'deep learning', 'ai', 'nlp', 'computer vision',
    'tensorflow', 'pytorch', 'keras', 'scikit-learn',
    'docker', 'kubernetes', 'aws', 'azure', 'gcp',
    'data analysis', 'data science', 'statistics', 'algorithms',
    'git', 'agile', 'scrum', 'rest api', 'graphql',
    'mongodb', 'postgresql', 'redis', 'kafka',
    'leadership', 'communication', 'problem solving'
]

# Filler Words
FILLER_WORDS: List[str] = ['um', 'uh', 'like', 'you know', 'maybe', 'perhaps', 'kind of']