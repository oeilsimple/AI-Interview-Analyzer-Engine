

import os
import json
import pickle
import logging
from typing import List, Dict, Tuple

import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

logging.basicConfig(
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


class ResumeVectorDB:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        try:
            logger.info(f"Loading model: {model_name}")
            self.model = SentenceTransformer(model_name)
        except Exception as e:
            logger.error(f"Model load failed: {e}")
            raise
        self.dimension = 384
        self.index = None
        self.resumes: List[str] = []
        self.resume_metadata: List[Dict] = []

    def create_index(self):
        try:
            self.index = faiss.IndexFlatL2(self.dimension)
            logger.info("FAISS index created")
        except Exception as e:
            logger.error(f"Index creation failed: {e}")
            raise

    def generate_embeddings(self, texts: List[str]) -> np.ndarray:
        try:
            logger.info(f"Generating embeddings for {len(texts)} items")
            emb = self.model.encode(texts, show_progress_bar=False)
            return np.array(emb).astype("float32")
        except Exception as e:
            logger.error(f"Embedding failed: {e}")
            raise

    def add_resumes(self, resumes: List[str], metadata: List[Dict] = None):
        try:
            if not resumes:
                logger.error("Empty resume list")
                return
            if self.index is None:
                self.create_index()
            embeddings = self.generate_embeddings(resumes)
            self.index.add(embeddings)
            start = len(self.resumes)
            self.resumes.extend(resumes)
            if metadata:
                self.resume_metadata.extend(metadata)
            else:
                for i, r in enumerate(resumes, start=start):
                    self.resume_metadata.append({"candidate_id": f"GEN_{i}", "resume": r[:200]})
            logger.info(f"Added {len(resumes)} resumes (Total = {self.index.ntotal})")
        except Exception as e:
            logger.error(f"Add resumes failed: {e}")
            raise

    def search(self, job_description: str, top_k: int = 5) -> List[Dict]:
        try:
            if self.index is None or self.index.ntotal == 0:
                logger.warning("No resumes available")
                return []
            if not job_description.strip():
                logger.error("Empty JD")
                return []
            jd = self.model.encode([job_description]).astype("float32")
            distances, indices = self.index.search(jd, top_k)
            results = []
            for rank, (idx, dist) in enumerate(zip(indices[0], distances[0]), 1):
                sim = round(float(1 / (1 + dist)), 4)
                results.append(
                    {
                        "rank": rank,
                        "candidate_id": self.resume_metadata[idx].get("candidate_id", idx),
                        "similarity": sim,
                        "distance": round(float(dist), 4),
                        "metadata": self.resume_metadata[idx],
                        "preview": self.resumes[idx][:300] + "...",
                    }
                )
            return results
        except Exception as e:
            logger.error(f"Search failed: {e}")
            return []

    def save(self, index_path="resume_index.faiss", data_path="resume_data.pkl"):
        try:
            if self.index:
                faiss.write_index(self.index, index_path)
                logger.info(f"Index saved: {index_path}")
            with open(data_path, "wb") as f:
                pickle.dump({"resumes": self.resumes, "metadata": self.resume_metadata}, f)
            logger.info(f"Data saved: {data_path}")
        except Exception as e:
            logger.error(f"Save failed: {e}")
            raise

    def load(self, index_path="resume_index.faiss", data_path="resume_data.pkl"):
        try:
            if os.path.exists(index_path):
                self.index = faiss.read_index(index_path)
                logger.info("Index loaded")
            else:
                logger.error("Index file missing")
                return
            if os.path.exists(data_path):
                with open(data_path, "rb") as f:
                    data = pickle.load(f)
                    self.resumes = data["resumes"]
                    self.resume_metadata = data["metadata"]
                logger.info(f"Loaded {len(self.resumes)} resumes")
            else:
                logger.error("Data file missing")
        except Exception as e:
            logger.error(f"Load failed: {e}")
            raise


def generate_sample_resumes(num_resumes=1000) -> Tuple[List[str], List[Dict]]:
    try:
        logger.info(f"Generating {num_resumes} sample resumes")
        skills = ["Python", "Java", "ML", "DL", "NLP", "CV", "AWS", "Docker", "SQL"]
        roles = ["Software Engineer", "ML Engineer", "Data Scientist"]
        companies = ["TechCorp", "AI Labs", "Cloud Systems"]
        resumes, metadata = [], []
        for i in range(num_resumes):
            sk = np.random.choice(skills, 7, replace=False)
            years = np.random.randint(1, 10)
            role = np.random.choice(roles)
            resume = f"{role} with {years} years at {np.random.choice(companies)}. Skills: {', '.join(sk)}."
            resumes.append(resume)
            metadata.append(
                {"candidate_id": f"CAND_{i:04d}", "name": f"Candidate {i}", "role": role, "years": years, "skills": list(sk)}
            )
        return resumes, metadata
    except Exception as e:
        logger.error(f"Sample generation failed: {e}")
        raise


def main():
    try:
        db = ResumeVectorDB()
        resumes, metadata = generate_sample_resumes(1000)
        db.add_resumes(resumes, metadata)
        db.save()
        jd = "Looking for ML Engineer with strong Python, TensorFlow, PyTorch, AWS experience."
        results = db.search(jd, top_k=5)
        with open("top_candidates.json", "w") as f:
            json.dump(results, f, indent=2)
        logger.info("Search results saved")
    except Exception as e:
        logger.error(f"Execution failed: {e}")


if __name__ == "__main__":
    main()
