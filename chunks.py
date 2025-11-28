
# from typing import List
# from collections import defaultdict, deque
# import time
# import threading


# # ============================================================================
# # Q12: Text Chunking with Overlap
# # ============================================================================

# def chunk_text_with_overlap(text: str, chunk_size: int = 400, 
#                             overlap: int = 80) -> List[str]:
#     """
#     Chunk long transcripts into overlapping segments
    
#     Args:
#         text: Input text to chunk
#         chunk_size: Size of each chunk in tokens
#         overlap: Number of overlapping tokens between chunks
        
#     Returns:
#         List of text chunks
#     """
#     # Simple word-based tokenization (for production, use proper tokenizer)
#     tokens = text.split()
    
#     if len(tokens) <= chunk_size:
#         return [text]
    
#     chunks = []
#     start_idx = 0
    
#     while start_idx < len(tokens):
#         # Get chunk
#         end_idx = start_idx + chunk_size
#         chunk_tokens = tokens[start_idx:end_idx]
#         chunk_text = ' '.join(chunk_tokens)
#         chunks.append(chunk_text)
        
#         # Move start index, accounting for overlap
#         start_idx += (chunk_size - overlap)
        
#         # Break if we're at the end
#         if end_idx >= len(tokens):
#             break
    
#     return chunks


# def chunk_text_with_overlap_advanced(text: str, chunk_size: int = 400,
#                                      overlap: int = 80,
#                                      use_sentences: bool = True) -> List[dict]:
#     """
#     Advanced chunking with sentence boundary awareness
    
#     Args:
#         text: Input text to chunk
#         chunk_size: Target size of each chunk in tokens
#         overlap: Number of overlapping tokens
#         use_sentences: Try to break at sentence boundaries
        
#     Returns:
#         List of dictionaries with chunk info
#     """
#     import re
    
#     # Tokenize
#     tokens = text.split()
    
#     if len(tokens) <= chunk_size:
#         return [{
#             'chunk_id': 0,
#             'text': text,
#             'start_token': 0,
#             'end_token': len(tokens),
#             'token_count': len(tokens)
#         }]
    
#     chunks = []
#     chunk_id = 0
#     start_idx = 0
    
#     # Split into sentences if requested
#     if use_sentences:
#         sentences = re.split(r'[.!?]+', text)
#         sentences = [s.strip() for s in sentences if s.strip()]
    
#     while start_idx < len(tokens):
#         end_idx = min(start_idx + chunk_size, len(tokens))
        
#         # Try to end at sentence boundary if using sentences
#         if use_sentences and end_idx < len(tokens):
#             # Look for sentence end within last 50 tokens
#             chunk_text_temp = ' '.join(tokens[start_idx:end_idx])
#             last_period = max(
#                 chunk_text_temp.rfind('.'),
#                 chunk_text_temp.rfind('!'),
#                 chunk_text_temp.rfind('?')
#             )
            
#             if last_period > len(chunk_text_temp) * 0.7:  # If found in last 30%
#                 # Adjust end_idx to sentence boundary
#                 adjusted_text = chunk_text_temp[:last_period + 1]
#                 adjusted_tokens = adjusted_text.split()
#                 end_idx = start_idx + len(adjusted_tokens)
        
#         # Create chunk
#         chunk_tokens = tokens[start_idx:end_idx]
#         chunk_text = ' '.join(chunk_tokens)
        
#         chunk_info = {
#             'chunk_id': chunk_id,
#             'text': chunk_text,
#             'start_token': start_idx,
#             'end_token': end_idx,
#             'token_count': len(chunk_tokens)
#         }
        
#         chunks.append(chunk_info)
#         chunk_id += 1
        
#         # Move to next chunk with overlap
#         start_idx = end_idx - overlap
        
#         # Break if at end
#         if end_idx >= len(tokens):
#             break
    
#     return chunks



# def demo_chunking():
#     """Demonstrate text chunking"""
#     print("\n" + "="*70)
#     print("DEMO: TEXT CHUNKING WITH OVERLAP")
#     print("="*70 + "\n")
    
#     # Sample long text
#     long_text = """
    # Machine learning is a subset of artificial intelligence that enables systems to learn 
    # and improve from experience without being explicitly programmed. It focuses on the 
    # development of computer programs that can access data and use it to learn for themselves.
    # The process of learning begins with observations or data, such as examples, direct 
    # experience, or instruction, in order to look for patterns in data and make better 
    # decisions in the future based on the examples that we provide. The primary aim is to 
    # allow the computers to learn automatically without human intervention or assistance 
    # and adjust actions accordingly. Deep learning is a subset of machine learning where 
    # artificial neural networks, algorithms inspired by the human brain, learn from large 
    # amounts of data. Neural networks with multiple layers can progressively extract higher 
    # level features from raw input. For example, in image processing, lower layers may 
    # identify edges, while higher layers may identify concepts relevant to a human such as 
    # digits or letters or faces.
#     """ * 5  # Make it longer
    
#     # Basic chunking
#     chunks = chunk_text_with_overlap(long_text, chunk_size=50, overlap=10)
    
#     print(f"Original text length: {len(long_text.split())} words")
#     print(f"Number of chunks: {len(chunks)}")
#     print(f"Chunk size: 50 tokens, Overlap: 10 tokens\n")
    
#     for i, chunk in enumerate(chunks[:3], 1):  # Show first 3
#         print(f"Chunk {i}:")
#         print(f"  Length: {len(chunk.split())} words")
#         print(f"  Preview: {chunk[:100]}...")
#         print()
    
#     # Advanced chunking
#     print("\n" + "-"*70)
#     print("ADVANCED CHUNKING (with sentence boundaries)")
#     print("-"*70 + "\n")
    
#     advanced_chunks = chunk_text_with_overlap_advanced(
#         long_text, 
#         chunk_size=50, 
#         overlap=10,
#         use_sentences=True
#     )
    
#     for i, chunk_info in enumerate(advanced_chunks[:3], 1):
#         print(f"Chunk {i}:")
#         print(f"  ID: {chunk_info['chunk_id']}")
#         print(f"  Tokens: {chunk_info['start_token']}-{chunk_info['end_token']}")
#         print(f"  Count: {chunk_info['token_count']}")
#         print(f"  Preview: {chunk_info['text'][:100]}...")
#         print()



# def main():
#     """Run all demos"""
#     demo_chunking()


# if __name__ == "__main__":
#     main()










from typing import List
import re
from langchain_text_splitters import RecursiveCharacterTextSplitter, TokenTextSplitter

def chunk_text_basic(text: str, chunk_size: int = 400, overlap: int = 80) -> List[str]:
    tokens = text.split()
    if len(tokens) <= chunk_size:
        return [text]
    chunks = []
    start = 0
    while start < len(tokens):
        end = start + chunk_size
        chunks.append(' '.join(tokens[start:end]))
        start += chunk_size - overlap
        if end >= len(tokens):
            break
    return chunks

def chunk_text_advanced(text: str, chunk_size: int = 400, overlap: int = 80) -> List[dict]:
    tokens = text.split()
    if len(tokens) <= chunk_size:
        return [{
            'chunk_id': 0,
            'text': text,
            'start_token': 0,
            'end_token': len(tokens),
            'token_count': len(tokens)
        }]
    chunks = []
    chunk_id = 0
    start = 0
    while start < len(tokens):
        end = min(start + chunk_size, len(tokens))
        temp = ' '.join(tokens[start:end])
        last_punctuation = max(temp.rfind('.'), temp.rfind('!'), temp.rfind('?'))
        if last_punctuation > len(temp) * 0.7:
            adjusted = temp[:last_punctuation + 1]
            end = start + len(adjusted.split())
        chunk_tokens = tokens[start:end]
        chunks.append({
            'chunk_id': chunk_id,
            'text': ' '.join(chunk_tokens),
            'start_token': start,
            'end_token': end,
            'token_count': len(chunk_tokens)
        })
        chunk_id += 1
        start = end - overlap
        if end >= len(tokens):
            break
    return chunks

def chunk_langchain_recursive(text: str, chunk_size: int = 400, overlap: int = 80) -> List[str]:
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=overlap)
    return splitter.split_text(text)

def chunk_langchain_token(text: str, chunk_size: int = 400, overlap: int = 80) -> List[str]:
    splitter = TokenTextSplitter(chunk_size=chunk_size, chunk_overlap=overlap)
    return splitter.split_text(text)

def chunk_all(text: str) -> dict:
    return {
        "basic": chunk_text_basic(text),
        "advanced": chunk_text_advanced(text),
        "lc_recursive": chunk_langchain_recursive(text),
        "lc_token": chunk_langchain_token(text)
    }

if __name__ == "__main__":

    text = """
    Machine learning is a subset of artificial intelligence that enables systems to learn 
        and improve from experience without being explicitly programmed. It focuses on the 
        development of computer programs that can access data and use it to learn for themselves.
        The process of learning begins with observations or data, such as examples, direct 
        experience, or instruction, in order to look for patterns in data and make better 
        decisions in the future based on the examples that we provide. The primary aim is to 
        allow the computers to learn automatically without human intervention or assistance 
        and adjust actions accordingly. Deep learning is a subset of machine learning where 
        artificial neural networks, algorithms inspired by the human brain, learn from large 
        amounts of data. Neural networks with multiple layers can progressively extract higher 
        level features from raw input. For example, in image processing, lower layers may 
        identify edges, while higher layers may identify concepts relevant to a human such as 
        digits or letters or faces.
    """

    basic_chunks = chunk_text_basic(text)
    advanced_chunks = chunk_text_advanced(text)
    recursive_chunks = chunk_langchain_recursive(text)
    token_chunks = chunk_langchain_token(text)
    all_chunks = chunk_all(text)

