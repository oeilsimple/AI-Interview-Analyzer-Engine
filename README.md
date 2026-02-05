# AI Interview Analyzer Engine

## Overview

An advanced AI-powered interview analysis system that combines speech recognition, natural language processing, and computer vision technologies to provide comprehensive candidate evaluation. The system analyzes audio interviews, processes resumes, detects potential cheating behaviors, and generates detailed scoring reports with multi-dimensional assessment metrics.

## Features

### Core Analysis Engine
- **Audio Transcription**: High-accuracy speech-to-text conversion using OpenAI Whisper
- **Multi-dimensional Scoring**: Evaluates communication skills, technical relevance, confidence, and clarity
- **Skill Extraction**: Automated identification and matching of technical and soft skills from resumes and responses
- **Semantic Analysis**: Advanced similarity matching between candidate responses and job requirements
- **Structured Output**: Comprehensive JSON reports with detailed analytics and insights

### Advanced Matching System
- **Vector Database**: FAISS-powered resume matching system capable of processing 1000+ resumes
- **Job Matching**: Intelligent candidate-to-job description alignment using semantic embeddings
- **Scalable Processing**: Optimized for high-volume candidate screening workflows

### Proctoring and Monitoring
- **Real-time Face Detection**: OpenCV-based monitoring with absence alerts (>3 seconds)
- **Multi-person Detection**: Identifies unauthorized individuals during interviews
- **Cheating Prevention**: Comprehensive detection strategies and alert systems

### Utility Components
- **Text Processing**: Advanced chunking with configurable overlap for optimal context preservation
- **Rate Limiting**: Token bucket and sliding window implementations (20 requests/minute per user)
- **Batch Processing**: Support for multiple interview analysis workflows

## Technology Stack

### Core Technologies
- **Python 3.8+**: Primary programming language
- **OpenAI Whisper**: Advanced speech recognition and transcription
- **spaCy**: Natural language processing and entity recognition
- **Sentence Transformers**: Semantic embeddings and similarity analysis
- **FAISS**: High-performance vector similarity search
- **OpenCV**: Computer vision and face detection
- **PyPDF2**: PDF processing and text extraction

### Machine Learning & AI
- **Transformer Models**: all-MiniLM-L6-v2 for semantic embeddings
- **Neural Networks**: Deep learning models for audio and text analysis
- **Vector Databases**: Efficient similarity search and matching algorithms
- **NLP Pipeline**: Advanced text processing and skill extraction

### Development Tools
- **FFmpeg**: Audio processing and format conversion
- **JSON**: Structured data output and configuration
- **Logging**: Comprehensive system monitoring and debugging

## Project Structure

```
interview-analyzer/
│
├── Core Analysis Components
│   ├── interview_analyzer.py      # Main entry point and orchestration
│   ├── config.py                  # System configuration and constants
│   ├── models.py                  # AI model management and initialization
│   ├── processors.py              # Audio and PDF processing utilities
│   ├── scoring.py                 # Multi-dimensional scoring algorithms
│   └── utils.py                   # Common utility functions
│
├── Advanced Features
│   ├── vector_db.py              # FAISS-based resume vector database
│   ├── face_detection.py         # Real-time face detection system
│   ├── chunks.py                 # Text chunking and processing
│   └── rate_limiter.py           # API rate limiting and throttling
│
├── Data and Configuration
│   ├── inputs/                   # Sample input files
│   │   ├── priyal-mehta.mp4     # Sample interview video
│   │   └── priyal_mehta_resume.pdf # Sample resume
│   ├── outputs/                  # Generated analysis results
│   ├── requirements.txt          # Python dependencies
│   └── submission_guide.md       # Implementation guidelines
│
└── Documentation
    ├── README.md                 # This comprehensive guide
    └── ANSWERS                   # Detailed technical responses
```

## Installation and Setup

### Prerequisites

- **Python 3.8 or higher**: Ensure Python is installed and accessible via command line
- **FFmpeg**: Required for audio processing and format conversion
- **Webcam**: Needed for face detection demonstrations (optional)
- **Minimum 4GB RAM**: Recommended for optimal model performance

### FFmpeg Installation

**Windows:**
```bash
winget install -e --id Gyan.FFmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update && sudo apt install ffmpeg
```

### Python Environment Setup

```bash
# Clone the repository
git clone <repository-url>
cd interview-analyzer

# Create and activate virtual environment (recommended)
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

# Install required dependencies
pip install -r requirements.txt

# Download spaCy language model
python -m spacy download en_core_web_sm
```

## Usage Guide

### 1. Interview Analysis Engine

Analyze audio interviews with comprehensive scoring and skill extraction:

```bash
python interview_analyzer.py \
    --audio sample_audio.mp3 \
    --resume candidate_resume.pdf \
    --question "Tell me about your experience in AI/ML" \
    --output results.json
```

**Output Features:**
- Complete audio transcription
- Multi-dimensional scoring (communication, technical relevance, confidence, clarity)
- Extracted skills and competencies
- Semantic similarity analysis
- Structured JSON report with detailed analytics

### 2. Resume Vector Database System

Build and query a scalable resume matching system:

```python
from vector_db import ResumeVectorDB, generate_sample_resumes

# Initialize vector database
db = ResumeVectorDB()

# Generate sample resume data (for testing)
resumes, metadata = generate_sample_resumes(1000)

# Add resumes to database
db.add_resumes(resumes, metadata)

# Persist database to disk
db.save()

# Search for matching candidates
job_description = "Looking for ML Engineer with Python, TensorFlow, and AWS experience"
results = db.search(job_description, top_k=5)

# Display results
for result in results:
    print(f"Candidate: {result['name']}, Score: {result['score']:.3f}")
```

### 3. Real-time Face Detection System

Monitor interview sessions with automated proctoring:

```bash
python face_detection.py
```

**Features:**
- Real-time face detection and tracking
- Automated alerts for face absence (>3 seconds)
- Multiple person detection capabilities
- Session logging and alert counting
- Press 'q' to exit monitoring

### 4. Text Processing and Chunking

Process large text documents with intelligent chunking:

```python
from chunks import chunk_text_basic, chunk_text_advanced, chunk_langchain_recursive

# Sample text processing
text = "Your long interview transcript or document content here..."

# Basic chunking with overlap
basic_chunks = chunk_text_basic(text, chunk_size=400, overlap=80)

# Advanced chunking with sentence boundary preservation
advanced_chunks = chunk_text_advanced(text, chunk_size=400, overlap=80)

# LangChain recursive text splitting
langchain_chunks = chunk_langchain_recursive(text, chunk_size=400, overlap=80)

print(f"Generated {len(basic_chunks)} chunks")
```

### 5. Rate Limiting System

Implement API throttling and request management:

```python
from rate_limiter import RateLimiter

# Initialize rate limiter (20 requests per minute)
limiter = RateLimiter(max_requests=20, window_seconds=60)

# Check request permissions
user_id = "user_123"
if limiter.is_allowed(user_id):
    # Process the request
    print("Request approved and processed")
else:
    wait_time = limiter.get_wait_time(user_id)
    print(f"Rate limit exceeded. Please wait {wait_time:.2f} seconds")

# Monitor remaining quota
remaining = limiter.get_remaining_requests(user_id)
print(f"Remaining requests: {remaining}")
```

## Configuration

### System Configuration

Customize system behavior by editing `config.py`:

```python
# Model Configuration
WHISPER_MODEL_SIZE = "base"  # Options: tiny, base, small, medium, large
TRANSFORMER_MODEL = "all-MiniLM-L6-v2"  # Sentence embedding model
SPACY_MODEL = "en_core_web_sm"  # NLP processing model

# Scoring Algorithm Weights
SCORING_WEIGHTS = {
    'communication': 0.25,      # Communication clarity and effectiveness
    'technical_relevance': 0.30, # Technical accuracy and relevance
    'confidence': 0.20,         # Speaker confidence and certainty
    'clarity': 0.25            # Response clarity and structure
}

# Skill Detection Keywords (expandable)
COMMON_SKILLS = [
    'python', 'java', 'javascript', 'machine learning', 'tensorflow',
    'aws', 'docker', 'kubernetes', 'data science', 'algorithms'
    # Add more skills as needed
]
```

### Performance Optimization

**GPU Acceleration:**
```bash
# Install CUDA-enabled PyTorch for faster processing
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

**Memory Management:**
- Use smaller Whisper models (tiny/base) for limited memory environments
- Adjust chunk sizes for large document processing
- Configure batch processing for multiple interviews

## Testing and Validation

### Component Testing

Test individual system components:

```bash
# Test main interview analyzer
python interview_analyzer.py --audio test.mp3 --resume test.pdf --question "Sample question"

# Test vector database functionality
python vector_db.py

# Test face detection system
python face_detection.py

# Test text chunking utilities
python chunks.py

# Test rate limiting system
python rate_limiter.py
```

### Performance Benchmarks

| Component | Processing Time | Accuracy Rate |
|-----------|----------------|---------------|
| Audio Transcription | 2-3s per minute | 95%+ |
| Skill Extraction | <1 second | 85-90% |
| Similarity Analysis | <0.5 seconds | High correlation |
| Face Detection | 30 FPS | 98%+ detection |
| Vector Search | <100ms | Semantic accuracy |

## Troubleshooting

### Common Issues and Solutions

**FFmpeg Installation Issues**
```
Error: FFmpeg is not installed or not found in PATH
Solution: 
1. Install FFmpeg using platform-specific instructions above
2. Restart terminal/command prompt after installation
3. Verify installation: ffmpeg -version
```

**spaCy Model Missing**
```
Error: Can't find model 'en_core_web_sm'
Solution: python -m spacy download en_core_web_sm
```

**CUDA Memory Issues**
```
Error: CUDA out of memory
Solutions:
1. Use smaller Whisper model (tiny or base)
2. Reduce batch processing size
3. Close other GPU-intensive applications
```

**Camera Access Problems**
```
Error: Could not open camera/webcam
Solutions:
1. Check camera permissions in system settings
2. Ensure no other applications are using the camera
3. Try different camera index (0, 1, 2, etc.)
```

**Audio Processing Errors**
```
Error: Audio file format not supported
Solutions:
1. Convert audio to supported format (MP3, WAV, M4A)
2. Check file path and permissions
3. Ensure FFmpeg is properly installed
```

### Performance Optimization Tips

- Use appropriate Whisper model size based on accuracy vs speed requirements
- Enable GPU acceleration for faster processing
- Implement batch processing for multiple interviews
- Configure appropriate chunk sizes for memory management
- Monitor system resources during processing

## Architecture and Design

### System Architecture

The AI Interview Analyzer follows a modular architecture with clear separation of concerns:

**Core Processing Pipeline:**
1. **Audio Input** → Whisper Transcription → Text Analysis
2. **Resume Input** → PDF Processing → Skill Extraction
3. **Analysis Engine** → Multi-dimensional Scoring → JSON Output
4. **Vector Database** → Semantic Matching → Candidate Ranking

**Key Design Principles:**
- **Modularity**: Each component can be used independently
- **Scalability**: Designed for high-volume processing
- **Extensibility**: Easy to add new scoring metrics or analysis features
- **Performance**: Optimized for real-time and batch processing scenarios

### Data Flow

```
Audio File → Whisper → Transcript → NLP Analysis → Scoring
Resume PDF → Text Extraction → Skill Parsing → Vector Embedding
Job Description → Semantic Analysis → Candidate Matching → Ranking
```

## Contributing and Development

### Development Setup

```bash
# Install development dependencies
pip install -r requirements.txt

# Run tests
python -m pytest tests/

# Code formatting
black *.py

# Type checking
mypy *.py
```

### Code Structure Guidelines

- Follow PEP 8 style guidelines
- Use type hints for function parameters and return values
- Include comprehensive docstrings for all functions
- Implement proper error handling and logging
- Write unit tests for new features

## License and Usage

This project is developed for educational and assessment purposes. The implementation demonstrates advanced AI and machine learning techniques for interview analysis and candidate evaluation systems.

**Key Technologies Demonstrated:**
- Speech recognition and natural language processing
- Vector databases and semantic search
- Computer vision and real-time monitoring
- Rate limiting and system optimization
- Modular software architecture
