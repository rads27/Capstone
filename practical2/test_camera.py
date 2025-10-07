#!/usr/bin/env python3
"""
Test camera and face detection directly using OpenCV
This bypasses browser restrictions and tests camera hardware directly
"""

import cv2
import sys

def test_camera():
    print("=" * 60)
    print("🎥 Camera & Face Detection Test")
    print("=" * 60)
    
    # Load face cascade
    print("\n1. Loading face detection model...")
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    
    if face_cascade.empty():
        print("❌ Error: Could not load face cascade!")
        return
    print("✅ Face detection model loaded")
    
    # Try to open camera
    print("\n2. Opening camera...")
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ Error: Could not open camera!")
        print("\nTroubleshooting:")
        print("- Check if camera is connected")
        print("- Check if camera is being used by another app")
        print("- On Linux, run: ls -l /dev/video*")
        return
    
    print("✅ Camera opened successfully!")
    
    # Get camera properties
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = int(cap.get(cv2.CAP_PROP_FPS))
    
    print(f"\n📹 Camera Info:")
    print(f"   Resolution: {width}x{height}")
    print(f"   FPS: {fps}")
    
    print("\n3. Starting face detection...")
    print("   Press 'q' to quit")
    print("   Press 's' to save screenshot")
    print("-" * 60)
    
    frame_count = 0
    face_detected = False
    
    while True:
        ret, frame = cap.read()
        
        if not ret:
            print("❌ Error: Could not read frame!")
            break
        
        frame_count += 1
        
        # Convert to grayscale for face detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )
        
        # Draw rectangles around faces
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            cv2.putText(frame, 'Face', (x, y-10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
            if not face_detected:
                print("✅ Face detected!")
                face_detected = True
        
        # Display info on frame
        info_text = f"Faces: {len(faces)} | Frame: {frame_count}"
        cv2.putText(frame, info_text, (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Show frame
        cv2.imshow('Face Detection Test - Press Q to quit', frame)
        
        # Handle key presses
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('s'):
            filename = f'screenshot_{frame_count}.jpg'
            cv2.imwrite(filename, frame)
            print(f"📸 Screenshot saved: {filename}")
    
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    
    print("\n" + "=" * 60)
    print("✅ Test completed!")
    print(f"   Total frames: {frame_count}")
    print(f"   Face detected: {'Yes' if face_detected else 'No'}")
    print("=" * 60)

if __name__ == '__main__':
    try:
        test_camera()
    except KeyboardInterrupt:
        print("\n\n⚠️ Test interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
