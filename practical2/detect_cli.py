#!/usr/bin/env python3
"""
Command-line interface for face detection
"""

import argparse
from face_detector import FaceDetector
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description='Face Detection Tool')
    parser.add_argument('mode', choices=['image', 'video', 'webcam', 'batch'],
                       help='Detection mode')
    parser.add_argument('-i', '--input', help='Input file or directory path')
    parser.add_argument('-d', '--duration', type=int, 
                       help='Duration for webcam mode (seconds)')
    parser.add_argument('--no-save', action='store_true',
                       help='Do not save output')
    
    args = parser.parse_args()
    
    detector = FaceDetector()
    
    if args.mode == 'image':
        if not args.input:
            print("Error: --input required for image mode")
            return
        
        print(f"Detecting faces in: {args.input}")
        results = detector.detect_faces_image(args.input, save_output=not args.no_save)
        
        print(f"\nResults:")
        print(f"Faces detected: {results['num_faces']}")
        for i, face in enumerate(results['faces'], 1):
            print(f"\nFace {i}:")
            print(f"  Position: ({face['x']}, {face['y']})")
            print(f"  Size: {face['width']}x{face['height']}")
            print(f"  Eyes detected: {face['eyes_detected']}")
            print(f"  Smile: {'Yes' if face['smile_detected'] else 'No'}")
        
        if 'output_path' in results:
            print(f"\nOutput saved to: {results['output_path']}")
    
    elif args.mode == 'video':
        if not args.input:
            print("Error: --input required for video mode")
            return
        
        print(f"Processing video: {args.input}")
        results = detector.detect_faces_video(args.input, save_output=not args.no_save)
        
        print(f"\nResults:")
        print(f"Frames processed: {results['frames_processed']}")
        print(f"Total faces detected: {results['total_faces_detected']}")
        print(f"Average faces per frame: {results['avg_faces_per_frame']:.2f}")
        
        if results['output_path']:
            print(f"Output saved to: {results['output_path']}")
    
    elif args.mode == 'webcam':
        print("Starting webcam face detection...")
        print("Press 'q' to quit, 's' to save screenshot")
        detector.detect_faces_webcam(duration=args.duration)
    
    elif args.mode == 'batch':
        if not args.input:
            print("Error: --input required for batch mode")
            return
        
        print(f"Batch processing directory: {args.input}")
        results = detector.batch_detect(args.input)
        
        print(f"\nDetailed results:")
        for result in results:
            print(f"{result['filename']}: {result['num_faces']} faces")

if __name__ == '__main__':
    main()
