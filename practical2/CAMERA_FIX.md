# Camera "Already in Use" Fix

## The Problem
Chrome's VideoCaptureService keeps the camera open even after closing tabs.

## Quick Fix

### Option 1: Restart Browser
1. **Close ALL Chrome windows**
2. Reopen Chrome
3. Go to http://localhost:5001/webcam
4. Allow camera access

### Option 2: Kill Chrome Processes
```bash
# Kill all Chrome processes holding camera
pkill -f "video_capture.mojom.VideoCaptureService"

# Then refresh your browser page
```

### Option 3: Use Firefox Instead
Firefox handles camera permissions better:
1. Open Firefox
2. Go to http://localhost:5001/we                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           bcam
3. Allow camera access

## Prevention
Always close browser tabs properly when done using webcam to release the camera.

## Check What's Using Camera
```bash
# See if anything is using camera
lsof /dev/video* 2>/dev/null

# Find Chrome video processes
ps aux | grep VideoCaptureService
```

## Manual Kill Command
```bash
# Find and kill the process
ps aux | grep VideoCaptureService | awk '{print $2}' | xargs kill
```
