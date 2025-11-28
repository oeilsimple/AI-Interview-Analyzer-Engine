# processors.py
import PyPDF2
from pathlib import Path
from utils import setup_logger

logger = setup_logger(__name__)

class FileProcessor:
    def __init__(self, whisper_model):
        self.whisper_model = whisper_model

    def transcribe_audio(self, audio_path: Path) -> str:
        """Transcribe audio using the loaded Whisper model."""
        try:
            logger.info(f"Transcribing audio: {audio_path.name}")
            result = self.whisper_model.transcribe(str(audio_path))
            transcript = result["text"]
            if not transcript.strip():
                logger.warning("Transcription resulted in empty text.")
            return transcript
        except Exception as e:
            logger.error(f"Error during transcription: {e}")
            raise

    def extract_resume_text(self, resume_path: Path) -> str:
        """Extract text from PDF resume."""
        try:
            logger.info(f"Extracting text from resume: {resume_path.name}")
            text = ""
            with open(resume_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                if len(pdf_reader.pages) == 0:
                    raise ValueError("PDF file is empty.")
                
                for page in pdf_reader.pages:
                    text += page.extract_text() or ""
            return text
        except Exception as e:
            logger.error(f"Error reading PDF: {e}")
            raise