#!/usr/bin/env python3
"""
Test camera with all available OpenCV backends
"""
import cv2

print("=" * 60)
print("Testing Camera with Different OpenCV Backends")
print("=" * 60)

backends = [
    (cv2.CAP_ANY, "CAP_ANY"),
    (cv2.CAP_V4L2, "CAP_V4L2"),
    (cv2.CAP_FFMPEG, "CAP_FFMPEG"),
    (cv2.CAP_GSTREAMER, "CAP_GSTREAMER"),
]

for backend_id, backend_name in backends:
    print(f"\n🔍 Trying {backend_name}...")
    try:
        cap = cv2.VideoCapture(0, backend_id)
        
        if cap.isOpened():
            print(f"   ✓ Camera opened with {backend_name}")
            
            # Try to read a frame
            ret, frame = cap.read()
            if ret and frame is not None:
                print(f"   ✅ SUCCESS! Frame captured successfully!")
                print(f"   📐 Resolution: {frame.shape[1]}x{frame.shape[0]}")
                print(f"   🎨 Channels: {frame.shape[2] if len(frame.shape) > 2 else 1}")
                print(f"\n🎉 {backend_name} works! Use this backend.")
                cap.release()
                break
            else:
                print(f"   ✗ Opened but couldn't read frame")
        else:
            print(f"   ✗ Couldn't open camera")
        
        cap.release()
    except Exception as e:
        print(f"   ✗ Error: {e}")
else:
    print("\n❌ None of the backends worked!")
    print("\nDebugging info:")
    print(f"OpenCV version: {cv2.__version__}")
    print("\nTry these commands in terminal:")
    print("1. v4l2-ctl --list-devices")
    print("2. cheese  # GUI camera test")
    print("3. ffplay -f v4l2 -i /dev/video0")

print("\n" + "=" * 60)
