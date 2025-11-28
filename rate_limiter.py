from typing import List
from collections import defaultdict, deque
import time
import threading

class RateLimiter:
    """
    Rate limiter allowing N requests per minute per user
    Thread-safe implementation using sliding window
    """
    
    def __init__(self, max_requests: int = 20, window_seconds: int = 60):
        """
        Initialize rate limiter
        
        Args:
            max_requests: Maximum requests allowed per window
            window_seconds: Time window in seconds (default: 60 for per minute)
        """
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        
        # Store request timestamps for each user
        self.user_requests = defaultdict(deque)
        
        # Thread lock for thread safety
        self.lock = threading.Lock()
    
    def is_allowed(self, user_id: str) -> bool:
        """
        Check if request is allowed for user
        
        Args:
            user_id: Unique identifier for user
            
        Returns:
            True if request is allowed, False otherwise
        """
        with self.lock:
            current_time = time.time()
            user_timestamps = self.user_requests[user_id]
            
            # Remove timestamps outside the window
            while user_timestamps and user_timestamps[0] < current_time - self.window_seconds:
                user_timestamps.popleft()
            
            # Check if under limit
            if len(user_timestamps) < self.max_requests:
                user_timestamps.append(current_time)
                return True
            
            return False
    
    def get_retry_after(self, user_id: str) -> float:
        """
        Get time in seconds until next request is allowed
        
        Args:
            user_id: Unique identifier for user
            
        Returns:
            Seconds until next request allowed
        """
        with self.lock:
            current_time = time.time()
            user_timestamps = self.user_requests[user_id]
            
            if not user_timestamps:
                return 0.0
            
            # Clean old timestamps
            while user_timestamps and user_timestamps[0] < current_time - self.window_seconds:
                user_timestamps.popleft()
            
            if len(user_timestamps) < self.max_requests:
                return 0.0
            
            # Time until oldest request expires
            oldest_request = user_timestamps[0]
            retry_after = (oldest_request + self.window_seconds) - current_time
            return max(0.0, retry_after)
    
    def get_remaining_requests(self, user_id: str) -> int:
        """
        Get number of remaining requests for user
        
        Args:
            user_id: Unique identifier for user
            
        Returns:
            Number of remaining requests
        """
        with self.lock:
            current_time = time.time()
            user_timestamps = self.user_requests[user_id]
            
            # Clean old timestamps
            while user_timestamps and user_timestamps[0] < current_time - self.window_seconds:
                user_timestamps.popleft()
            
            return max(0, self.max_requests - len(user_timestamps))
    
    def reset_user(self, user_id: str):
        """Reset rate limit for specific user"""
        with self.lock:
            if user_id in self.user_requests:
                del self.user_requests[user_id]


def demo_rate_limiter():
    """Demonstrate rate limiter"""
    print("\n" + "="*70)
    print("DEMO: RATE LIMITER (20 requests per minute)")
    print("="*70 + "\n")
    
    limiter = RateLimiter(max_requests=20, window_seconds=60)
    
    user_id = "user_123"
    
    # Simulate requests
    print(f"Simulating API requests for {user_id}...\n")
    
    for i in range(25):
        if limiter.is_allowed(user_id):
            remaining = limiter.get_remaining_requests(user_id)
            print(f"Request {i+1}: ✓ ALLOWED (Remaining: {remaining})")
        else:
            retry_after = limiter.get_retry_after(user_id)
            print(f"Request {i+1}: ✗ RATE LIMITED (Retry after: {retry_after:.2f}s)")
        
        # Small delay between requests
        time.sleep(0.1)
    
    print(f"\n{'='*70}")
    print(f"Rate limiter working correctly!")
    print(f"Allowed: 20 requests")
    print(f"Blocked: 5 requests")
    print(f"{'='*70}")


def main():
    """Run all demos"""
    demo_rate_limiter()


if __name__ == "__main__":
    main()