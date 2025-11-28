# main.py
import argparse
import json
import warnings
from pathlib import Path
import time
import os

# Internal imports
from utils import setup_logger, validate_path, check_ffmpeg  # <--- Import check_ffmpeg
from models import AIModelManager
from processors import FileProcessor
from scoring import InterviewScorer

# Filter warnings
warnings.filterwarnings('ignore')

logger = setup_logger("Main")

def parse_arguments():
    parser = argparse.ArgumentParser(description="Advanced Interview Audio Analyzer")
    
    parser.add_argument("--audio", "-a", required=True, type=str, help="Path to the audio file")
    parser.add_argument("--resume", "-r", required=True, type=str, help="Path to the resume file")
    parser.add_argument("--question", "-q", required=True, type=str, help="The question asked")
    parser.add_argument("--output", "-o", default="interview_result.json", type=str, help="Output JSON path")
    
    return parser.parse_args()

def main():
    start_time = time.time()
    args = parse_arguments()
    
    try:
        # 1. Validation
        logger.info("Validating environment and inputs...")
        check_ffmpeg()  # <--- Check for FFmpeg here
        
        audio_path = validate_path(args.audio)
        resume_path = validate_path(args.resume)
        
        # Ensure output directory exists
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # 2. Model Loading
        logger.info("Initializing AI models...")
        model_manager = AIModelManager()
        model_manager.load_models()
        # 3. Processing
        processor = FileProcessor(model_manager.get_whisper())
        
        logger.info("Processing files...")
        transcript = processor.transcribe_audio(audio_path)
        resume_text = processor.extract_resume_text(resume_path)
        
        # 4. Analysis
        logger.info("Analyzing content...")
        scorer = InterviewScorer(
            nlp_model=model_manager.get_nlp(),
            embedding_model=model_manager.get_embedding_model()
        )
        
        # Compute metrics
        scores = scorer.calculate_scores(transcript, args.question)
        skills_resume = scorer.extract_skills(resume_text)
        skills_answer = scorer.extract_skills(transcript)
        relevance_score = scorer.calculate_similarity(skills_resume, skills_answer)
        summary = scorer.generate_summary(scores, relevance_score, skills_resume, skills_answer)
        
        # 5. Output Generation
        output_data = {
            "metadata": {
                "audio_file": str(audio_path),
                "resume_file": str(resume_path),
                "question": args.question,
                "analysis_duration_sec": round(time.time() - start_time, 2)
            },
            "results": {
                "transcript": transcript,
                "scores": scores,
                "skills_detected_resume": skills_resume,
                "skills_detected_answer": skills_answer,
                "relevance_score": relevance_score,
                "summary": summary
            }
        }
        
        # Save to file
        output_path = Path(args.output)
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(output_data, f, indent=2)
            
        logger.info(f"Analysis complete! Results saved to: {output_path.absolute()}")
        logger.info("Summary: " + json.dumps(summary, indent=2))

    except KeyboardInterrupt:
        logger.warning("\nProcess interrupted by user.")
    except Exception as e:
        logger.critical(f"An unexpected error occurred: {str(e)}", exc_info=True)
        exit(1)

if __name__ == "__main__":
    main()