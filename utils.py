# utils.py
import logging
import sys
import shutil
from pathlib import Path

def setup_logger(name: str) -> logging.Logger:
    """Configures a standardized logger."""
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%H:%M:%S'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    
    return logger

def validate_path(path_str: str, check_exists: bool = True) -> Path:
    """Validates and returns a Path object."""
    path = Path(path_str)
    if check_exists and not path.exists():
        raise FileNotFoundError(f"File not found at path: {path_str}")
    return path

def check_ffmpeg():
    """Checks if FFmpeg is installed and accessible."""
    if not shutil.which("ffmpeg"):
        raise RuntimeError(
            "FFmpeg is not installed or not found in system PATH.\n"
            "Please install it via 'winget install -e --id Gyan.FFmpeg' "
            "or download from https://ffmpeg.org/download.html"
        )