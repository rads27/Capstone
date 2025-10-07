                                                                                                # 🎥 Camera Access Troubleshooting Guide

## ⚠️ Common Issues and Solutions

### Issue 1: "Error accessing camera: Cannot read properties of undefined (reading 'getUserMedia')"

**Cause:** Browser doesn't support camera API or page not accessed via secure context.

**Solutions:**

1. **Use localhost or 127.0.0.1:**
   ```
   ✅ http://localhost:5001
   ✅ http://127.0.0.1:5001
   ❌ http://192.168.x.x:5001 (won't work without HTTPS)
   ```

2. **Use a supported browser:**
   - ✅ Chrome (recommended)
   - ✅ Firefox
   - ✅ Edge
   - ❌ Internet Explorer

3. **Update your browser** to the latest version

---

### Issue 2: "Camera permission denied"

**Solutions:**

**Chrome:**
1. Click the 🔒 or 🎥 icon in address bar
2. Allow camera access
3. Refresh page

**Firefox:**
1. Click the ⓘ icon in address bar
2. Permissions → Camera → Allow
3. Refresh page

**Edge:**
1. Click site information icon
2. Camera → Allow
3. Refresh page

---

### Issue 3: "No camera found"

**Check:**
- Is webcam connected/enabled?
- Is webcam being used by another app?
- For laptops: Check if camera is physically covered
- Linux: Check camera permissions with `ls -l /dev/video*`

---

### Issue 4: "Camera already in use"

**Close these apps first:**
- Zoom
- Skype
- Teams
- OBS
- Any video recording software

---

## ✅ Quick Test

Run this in your browser console (F12):
```javascript
navigator.mediaDevices.getUserMedia({ video: true })
  .then(stream => {
    console.log('✅ Camera works!');
    stream.getTracks().forEach(track => track.stop());
  })
  .catch(err => console.error('❌ Camera error:', err));
```

---

## 🚀 Recommended Setup

### Start the App Correctly:
```bash
cd /home/atharva/Work/capstoneradha/practical2
source venv/bin/activate
python app.py
```

### Access the App:
```
Open: http://localhost:5001/webcam
```

### Allow Camera:
1. Click "Start Camera"
2. Click "Allow" when browser asks
3. ✅ Camera should work!

---

## 🔧 Linux-Specific Fixes

### Check if camera is detected:
```bash
ls -l /dev/video*
```

### Install v4l-utils:
```bash
sudo apt install v4l-utils
v4l2-ctl --list-devices
```

### Test camera with cheese:
```bash
sudo apt install cheese
cheese
```

### Fix permissions (if needed):
```bash
sudo usermod -a -G video $USER
# Logout and login again
```

---

## 🌐 Alternative: Use Image Upload Instead

If webcam doesn't work, you can still use face detection:

1. Go to: http://localhost:5001/
2. Click "Upload Image"
3. Select a photo with faces
4. ✅ Face detection will work!

---

## 📝 Working Configuration

**Tested & Working:**
- Ubuntu 20.04+ with Chrome
- Ubuntu 22.04+ with Firefox
- Localhost access (http://localhost:5001)
- Built-in laptop webcams
- USB webcams

**Known Issues:**
- IP address access without HTTPS
- Safari on older versions
- Webcams without proper drivers

---

## 🎯 Best Practice

For development:
```bash
# Always use localhost
cd /home/atharva/Work/capstoneradha/practical2
./run.sh

# Open in browser
http://localhost:5001/webcam
```

For production:
- Use HTTPS (required for camera access)
- Get SSL certificate
- Use proper domain name

---

## 💡 Still Not Working?

Try the **Image Upload** feature instead:
1. Take a photo with your phone
2. Upload it at: http://localhost:5001/
3. Face detection will work perfectly!

Or use **OpenCV direct method**:
```bash
cd /home/atharva/Work/capstoneradha/practical2
source venv/bin/activate
python test_camera.py
```

This will open an OpenCV window directly with face detection!
