"""
Section 3 - Q5: Face Detection Alert System
Detects face presence and raises alert if face disappears for > 3 seconds
"""

import cv2
import time
from datetime import datetime


class FaceDetectionAlert:
    def __init__(self, alert_threshold=3.0):
        """
        Initialize face detection system
        
        Args:
            alert_threshold: Time in seconds before raising alert
        """
        self.alert_threshold = alert_threshold
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        self.face_absent_start = None
        self.alert_triggered = False
        self.alert_count = 0
        
    def detect_faces(self, frame):
        """Detect faces in frame"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )
        return faces
    
    def draw_faces(self, frame, faces):
        """Draw rectangles around detected faces"""
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            cv2.putText(frame, "Face Detected", (x, y-10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        return frame
    
    def raise_alert(self, frame):
        """Display alert on frame"""
        self.alert_count += 1
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Log alert
        print(f"\n{'='*60}")
        print(f"⚠️  ALERT #{self.alert_count}")
        print(f"Time: {timestamp}")
        print(f"Reason: Face not detected for {self.alert_threshold} seconds")
        print(f"{'='*60}\n")
        
        # Visual alert on frame
        h, w = frame.shape[:2]
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, 0), (w, h), (0, 0, 255), -1)
        frame = cv2.addWeighted(frame, 0.7, overlay, 0.3, 0)
        
        cv2.putText(frame, "⚠️ ALERT: FACE NOT DETECTED!", (50, 50),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 3)
        cv2.putText(frame, f"Alert #{self.alert_count}", (50, 100),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        return frame
    
    def process_frame(self, frame):
        """Process single frame and handle alert logic"""
        faces = self.detect_faces(frame)
        current_time = time.time()
        
        if len(faces) > 0:
            # Face detected - reset timer
            if self.face_absent_start is not None:
                absence_duration = current_time - self.face_absent_start
                if absence_duration < self.alert_threshold:
                    # Face returned before alert threshold
                    self.face_absent_start = None
                    self.alert_triggered = False
            
            # Draw faces
            frame = self.draw_faces(frame, faces)
            
            # Status text
            cv2.putText(frame, "Status: MONITORING", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(frame, f"Faces: {len(faces)}", (10, 60),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            
        else:
            # No face detected
            if self.face_absent_start is None:
                # Start timer
                self.face_absent_start = current_time
                self.alert_triggered = False
            
            absence_duration = current_time - self.face_absent_start
            
            if absence_duration > self.alert_threshold and not self.alert_triggered:
                # Raise alert
                frame = self.raise_alert(frame)
                self.alert_triggered = True
            else:
                # Show warning
                remaining = max(0, self.alert_threshold - absence_duration)
                cv2.putText(frame, "⚠️ WARNING: No face detected!", (50, 50),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 165, 255), 2)
                cv2.putText(frame, f"Alert in: {remaining:.1f}s", (50, 90),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 165, 255), 2)
        
        # Always show alert count
        cv2.putText(frame, f"Total Alerts: {self.alert_count}", (10, 
                   frame.shape[0] - 20),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        return frame
    
    def run(self, camera_index=0):
        """Run face detection system"""
        print("Starting Face Detection Alert System...")
        print(f"Alert threshold: {self.alert_threshold} seconds")
        print("Press 'q' to quit\n")
        
        cap = cv2.VideoCapture(camera_index)
        
        if not cap.isOpened():
            print("Error: Could not open camera")
            return
        
        print("✓ Camera initialized")
        print("✓ Face detection active\n")
        
        try:
            while True:
                ret, frame = cap.read()
                
                if not ret:
                    print("Error: Failed to capture frame")
                    break
                
                # Process frame
                processed_frame = self.process_frame(frame)
                
                # Display
                cv2.imshow('Face Detection Alert System', processed_frame)
                
                # Check for quit
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    print("\nShutting down...")
                    break
        
        finally:
            cap.release()
            cv2.destroyAllWindows()
            print(f"\nSession Summary:")
            print(f"Total alerts triggered: {self.alert_count}")


def main():
    """Main entry point"""
    # Create detector with 3-second threshold
    detector = FaceDetectionAlert(alert_threshold=3.0)
    
    # Run detection
    detector.run(camera_index=0)


if __name__ == "__main__":
    main()
