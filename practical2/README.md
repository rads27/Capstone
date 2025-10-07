# Face Detection System

A comprehensive face detection system using OpenCV's Haar Cascade classifiers. This project provides multiple interfaces for face detection including a web interface, command-line tool, and real-time webcam detection.

## Features

- **Face Detection**: Detect faces in images and videos
- **Eye Detection**: Identify eyes within detected faces
- **Smile Detection**: Detect smiles on detected faces
- **Multiple Interfaces**:
  - Web Interface (Flask-based)
  - Command-line Tool
  - Real-time Webcam Detection
  - Batch Processing

## Installation

1. **Set up virtual environment:**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## Usage

### Web Interface

1. **Start the Flask server:**
```bash
./run.sh
```
Or manually:
```bash
cd /home/atharva/Work/capstoneradha/practical2
source venv/bin/activate
python app.py
```

2. **Open your browser:**
```
http://localhost:5001
```

3. **Features:**
   - Upload images for face detection
   - Real-time webcam detection
   - View detection results with bounding boxes
   - Download processed images

### Command-Line Tool

**Detect faces in an image:**
```bash
python detect_cli.py --mode image --input path/to/image.jpg
```

**Detect faces in a video:**
```bash
python detect_cli.py --mode video --input path/to/video.mp4
```

**Real-time webcam detection:**
```bash
python detect_cli.py --mode webcam
```

**Webcam with duration limit (30 seconds):**
```bash
python detect_cli.py --mode webcam --duration 30
```

**Batch process multiple images:**
```bash
python detect_cli.py --mode batch --input path/to/images/directory
```

### Python API

```python
from face_detector import FaceDetector

# Initialize detector
detector = FaceDetector()

# Detect faces in an image
result = detector.detect_faces_image('path/to/image.jpg')
print(f"Found {result['num_faces']} faces")

# Process each detected face
for face in result['faces']:
    print(f"Face at ({face['x']}, {face['y']})")
    print(f"Eyes detected: {face['eyes_detected']}")
    print(f"Smile detected: {face['smile_detected']}")

# Real-time webcam detection
detector.detect_faces_webcam()

# Process video file
detector.detect_faces_video('path/to/video.mp4')

# Batch process images
detector.batch_detect('path/to/images/directory')
```

## Detection Algorithms

### Haar Cascade Classifiers

The system uses three pre-trained Haar Cascade classifiers:

1. **Face Detection**: `haarcascade_frontalface_default.xml`
   - Detects frontal faces
   - Optimized for upright faces
   - Fast and reliable

2. **Eye Detection**: `haarcascade_eye.xml`
   - Detects eyes within face regions
   - Helps confirm face detection accuracy

3. **Smile Detection**: `haarcascade_smile.xml`
   - Detects smiling expressions
   - Works on lower half of face region

### Detection Parameters

```python
# Face detection parameters
scale_factor = 1.1    # Image pyramid scale
min_neighbors = 5     # Minimum neighbors for detection
min_size = (30, 30)   # Minimum face size

# Eye detection parameters
min_size = (20, 20)   # Minimum eye size

# Smile detection parameters
scale_factor = 1.8    # Less strict for smile detection
min_neighbors = 20    # More neighbors for accuracy
```

## Output Format

### Web API Response
```json
{
  "success": true,
  "num_faces": 2,
  "faces": [
    {
      "x": 100,
      "y": 150,
      "width": 120,
      "height": 120,
      "eyes_detected": 2,
      "smile_detected": true
    }
  ],
  "output_path": "output/detected_image.jpg"
}
```

### Visualization

- **Blue rectangles**: Detected faces
- **Green rectangles**: Detected eyes
- **Red rectangles**: Detected smiles

## File Structure

```
practical2/
├── app.py                 # Flask web application
├── face_detector.py       # Core detection engine
├── detect_cli.py          # Command-line interface
├── requirements.txt       # Python dependencies
├── run.sh                # Quick start script
├── static/
│   └── css/
│       └── style.css     # Web interface styles
├── templates/
│   ├── base.html         # Base template
│   ├── index.html        # Upload interface
│   ├── webcam.html       # Real-time detection
│   └── examples.html     # Documentation
├── uploads/              # Uploaded images (auto-created)
└── output/               # Processed images (auto-created)
```

## Dependencies

- **opencv-python**: 4.8.1.78 - Core computer vision library
- **opencv-contrib-python**: 4.8.1.78 - Additional OpenCV modules
- **Flask**: 3.0.0 - Web framework
- **Pillow**: Latest - Image processing
- **numpy**: Latest - Numerical operations

## Keyboard Controls (CLI)

### Webcam/Video Mode:
- **'q'**: Quit detection
- **'s'**: Save current frame

## Troubleshooting

### Camera not detected
```bash
# List available cameras
python -c "import cv2; print(cv2.VideoCapture(0).read())"
```

### Cascade files not found
The system automatically uses OpenCV's built-in cascade files. If you encounter errors, install opencv-contrib-python:
```bash
pip install opencv-contrib-python==4.8.1.78
```

### Poor detection results
- Ensure good lighting
- Face should be upright and frontal
- Minimum face size: 30x30 pixels
- Try adjusting detection parameters in `face_detector.py`

## Performance Tips

1. **Image Size**: Smaller images process faster. Consider resizing large images.
2. **Video Processing**: Lower resolution videos are faster.
3. **Webcam**: Use 640x480 resolution for real-time performance.
4. **Batch Processing**: Process images in batches for efficiency.

## License

This project is for educational purposes.

## Credits

- OpenCV Haar Cascade classifiers
- Flask web framework
- Computer Vision techniques from OpenCV documentation

## Author

Created for Practical 2: Face Detection System
