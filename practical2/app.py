from flask import Flask, render_template, request, jsonify, send_from_directory, Response
from werkzeug.utils import secure_filename
from face_detector import FaceDetector
import os
from pathlib import Path
import base64
import cv2
import numpy as np

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'bmp', 'mp4', 'avi', 'mov'}

# Create necessary directories
Path(app.config['UPLOAD_FOLDER']).mkdir(exist_ok=True)

# Initialize face detector
detector = FaceDetector()

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/webcam')
def webcam():
    """Webcam detection page"""
    return render_template('webcam.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload and face detection"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Detect faces
        file_ext = filename.rsplit('.', 1)[1].lower()
        
        if file_ext in ['mp4', 'avi', 'mov']:
            # Video processing
            results = detector.detect_faces_video(filepath)
        else:
            # Image processing
            results = detector.detect_faces_image(filepath)
            
            # Convert output image to base64 for display
            if 'output_image' in results:
                _, buffer = cv2.imencode('.jpg', results['output_image'])
                img_base64 = base64.b64encode(buffer).decode('utf-8')
                results['image_data'] = f'data:image/jpeg;base64,{img_base64}'
                del results['output_image']  # Remove numpy array from response
        
        return jsonify(results)
    
    return jsonify({'error': 'Invalid file type'}), 400

@app.route('/detected/<path:filename>')
def detected_file(filename):
    """Serve detected images/videos"""
    return send_from_directory('detected_faces', filename)

@app.route('/examples')
def examples():
    """Show example images page"""
    return render_template('examples.html')

def generate_frames():
    """Generate frames with face detection for video streaming"""
    camera = cv2.VideoCapture(0)
    
    if not camera.isOpened():
        # Return error frame
        error_frame = np.zeros((480, 640, 3), dtype=np.uint8)
        cv2.putText(error_frame, "Camera not available", (50, 240), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        _, buffer = cv2.imencode('.jpg', error_frame)
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + buffer.tobytes() + b'\r\n')
        return
    
    try:
        while True:
            success, frame = camera.read()
            if not success:
                break
            
            # Detect faces
            faces = detector.detect_faces(frame)
            eyes = detector.detect_eyes(frame)
            smiles = detector.detect_smiles(frame)
            
            # Draw face rectangles (blue)
            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
                cv2.putText(frame, 'Face', (x, y-10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)
            
            # Draw eye rectangles (green)
            for (x, y, w, h) in eyes:
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            
            # Draw smile rectangles (red)
            for (x, y, w, h) in smiles:
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 0, 255), 2)
            
            # Add stats overlay
            cv2.putText(frame, f'Faces: {len(faces)}', (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(frame, f'Eyes: {len(eyes)}', (10, 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(frame, f'Smiles: {len(smiles)}', (10, 90), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            # Encode frame as JPEG
            ret, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            
            # Yield frame in multipart format
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
    finally:
        camera.release()

@app.route('/video_feed')
def video_feed():
    """Video streaming route"""
    return Response(generate_frames(),
                   mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    print("Starting Face Detection Server...")
    print("Open http://localhost:5001 in your browser")
    app.run(debug=True, host='0.0.0.0', port=5001, threaded=True)
