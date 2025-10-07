import cv2
import numpy as np
from pathlib import Path

class FaceDetector:
    """Face detection using OpenCV Haar Cascades and DNN"""
    
    def __init__(self):
        # Load Haar Cascade for face detection
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        self.eye_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_eye.xml'
        )
        self.smile_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_smile.xml'
        )
        
        # Create output directory
        self.output_dir = Path('detected_faces')
        self.output_dir.mkdir(exist_ok=True)
    
    def detect_faces(self, frame):
        """Detect faces in a frame (for streaming)"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
        return faces
    
    def detect_eyes(self, frame):
        """Detect eyes in a frame (for streaming)"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        eyes = self.eye_cascade.detectMultiScale(gray, 1.3, 5)
        return eyes
    
    def detect_smiles(self, frame):
        """Detect smiles in a frame (for streaming)"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        smiles = self.smile_cascade.detectMultiScale(gray, 1.8, 20)
        return smiles
    
    def detect_faces_image(self, image_path, save_output=True):
        """
        Detect faces in a static image
        
        Args:
            image_path: Path to the image file
            save_output: Whether to save the output image
            
        Returns:
            dict with detection results
        """
        # Read image
        img = cv2.imread(str(image_path))
        if img is None:
            return {'error': 'Could not read image'}
        
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )
        
        results = {
            'num_faces': len(faces),
            'faces': [],
            'image_shape': img.shape
        }
        
        # Draw rectangles around faces
        for (x, y, w, h) in faces:
            # Draw face rectangle
            cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)
            
            # Region of interest for eyes and smile
            roi_gray = gray[y:y+h, x:x+w]
            roi_color = img[y:y+h, x:x+w]
            
            # Detect eyes
            eyes = self.eye_cascade.detectMultiScale(roi_gray)
            for (ex, ey, ew, eh) in eyes:
                cv2.rectangle(roi_color, (ex, ey), (ex+ew, ey+eh), (0, 255, 0), 2)
            
            # Detect smile
            smiles = self.smile_cascade.detectMultiScale(
                roi_gray,
                scaleFactor=1.8,
                minNeighbors=20
            )
            for (sx, sy, sw, sh) in smiles:
                cv2.rectangle(roi_color, (sx, sy), (sx+sw, sy+sh), (0, 0, 255), 2)
            
            # Add label
            cv2.putText(img, f'Face {len(results["faces"])+1}', 
                       (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 
                       0.9, (255, 0, 0), 2)
            
            results['faces'].append({
                'x': int(x),
                'y': int(y),
                'width': int(w),
                'height': int(h),
                'eyes_detected': len(eyes),
                'smile_detected': len(smiles) > 0
            })
        
        # Add summary text
        text = f"Faces Detected: {len(faces)}"
        cv2.putText(img, text, (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
        
        # Save output
        if save_output:
            output_path = self.output_dir / f'detected_{Path(image_path).name}'
            cv2.imwrite(str(output_path), img)
            results['output_path'] = str(output_path)
        
        results['output_image'] = img
        return results
    
    def detect_faces_webcam(self, duration=None):
        """
        Detect faces from webcam in real-time
        
        Args:
            duration: Number of seconds to run (None = until 'q' pressed)
        """
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("Error: Could not open webcam")
            return
        
        print("Press 'q' to quit")
        print("Press 's' to save screenshot")
        
        frame_count = 0
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            # Convert to grayscale
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            
            # Detect faces
            faces = self.face_cascade.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(30, 30)
            )
            
            # Draw rectangles and detect features
            for (x, y, w, h) in faces:
                # Face rectangle
                cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
                
                # ROI for eyes and smile
                roi_gray = gray[y:y+h, x:x+w]
                roi_color = frame[y:y+h, x:x+w]
                
                # Detect eyes
                eyes = self.eye_cascade.detectMultiScale(roi_gray)
                for (ex, ey, ew, eh) in eyes:
                    cv2.rectangle(roi_color, (ex, ey), (ex+ew, ey+eh), (0, 255, 0), 2)
                
                # Detect smile
                smiles = self.smile_cascade.detectMultiScale(
                    roi_gray,
                    scaleFactor=1.8,
                    minNeighbors=20
                )
                
                # Label
                label = "Smiling!" if len(smiles) > 0 else "Face"
                cv2.putText(frame, label, (x, y-10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.9, 
                           (255, 0, 0), 2)
            
            # Display info
            info_text = f"Faces: {len(faces)} | Frame: {frame_count}"
            cv2.putText(frame, info_text, (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, 
                       (0, 255, 255), 2)
            
            cv2.putText(frame, "Press 'q' to quit | 's' to save", 
                       (10, frame.shape[0] - 10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, 
                       (255, 255, 255), 1)
            
            # Display frame
            cv2.imshow('Face Detection', frame)
            
            # Handle keypresses
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('s'):
                # Save screenshot
                filename = self.output_dir / f'webcam_capture_{frame_count}.jpg'
                cv2.imwrite(str(filename), frame)
                print(f"Saved: {filename}")
            
            frame_count += 1
            
            # Check duration
            if duration and frame_count >= duration * 30:  # Assuming 30 FPS
                break
        
        cap.release()
        cv2.destroyAllWindows()
        
        return {'frames_processed': frame_count}
    
    def detect_faces_video(self, video_path, save_output=True):
        """
        Detect faces in a video file
        
        Args:
            video_path: Path to video file
            save_output: Whether to save output video
        """
        cap = cv2.VideoCapture(str(video_path))
        
        if not cap.isOpened():
            return {'error': 'Could not open video'}
        
        # Get video properties
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        # Setup video writer
        output_path = None
        out = None
        if save_output:
            output_path = self.output_dir / f'detected_{Path(video_path).name}'
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter(str(output_path), fourcc, fps, (width, height))
        
        frame_count = 0
        total_faces = 0
        
        print(f"Processing video: {video_path}")
        print(f"Total frames: {total_frames}")
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            # Convert to grayscale
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            
            # Detect faces
            faces = self.face_cascade.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(30, 30)
            )
            
            total_faces += len(faces)
            
            # Draw rectangles
            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
                cv2.putText(frame, 'Face', (x, y-10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.9, 
                           (255, 0, 0), 2)
            
            # Add info
            info = f"Frame: {frame_count}/{total_frames} | Faces: {len(faces)}"
            cv2.putText(frame, info, (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, 
                       (0, 255, 255), 2)
            
            # Write frame
            if out:
                out.write(frame)
            
            frame_count += 1
            
            # Show progress
            if frame_count % 30 == 0:
                print(f"Processed {frame_count}/{total_frames} frames...")
        
        cap.release()
        if out:
            out.release()
        
        print(f"Video processing complete!")
        
        return {
            'frames_processed': frame_count,
            'total_faces_detected': total_faces,
            'avg_faces_per_frame': total_faces / frame_count if frame_count > 0 else 0,
            'output_path': str(output_path) if output_path else None
        }
    
    def batch_detect(self, image_dir):
        """
        Detect faces in multiple images
        
        Args:
            image_dir: Directory containing images
        """
        image_dir = Path(image_dir)
        results = []
        
        image_extensions = ['.jpg', '.jpeg', '.png', '.bmp']
        images = [f for f in image_dir.iterdir() 
                 if f.suffix.lower() in image_extensions]
        
        print(f"Processing {len(images)} images...")
        
        for img_path in images:
            print(f"Processing: {img_path.name}")
            result = self.detect_faces_image(img_path)
            result['filename'] = img_path.name
            results.append(result)
        
        # Summary
        total_faces = sum(r['num_faces'] for r in results)
        print(f"\nBatch processing complete!")
        print(f"Total images: {len(results)}")
        print(f"Total faces detected: {total_faces}")
        
        return results
