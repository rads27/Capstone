#!/bin/bash
# Camera Diagnostic Script - Find what's using your camera

echo "🔍 Camera Diagnostic Tool"
echo "=========================="
echo ""

# Check if camera devices exist
echo "1. Checking for camera devices..."
if ls /dev/video* 1> /dev/null 2>&1; then
    echo "✅ Camera devices found:"
    ls -l /dev/video*
else
    echo "❌ No camera devices found!"
    echo "   Your camera might not be detected by the system."
fi
echo ""

# Check processes using video devices
echo "2. Checking processes using camera..."
if command -v lsof &> /dev/null; then
    CAMERA_USERS=$(sudo lsof /dev/video* 2>/dev/null)
    if [ -n "$CAMERA_USERS" ]; then
        echo "⚠️  Camera is being used by:"
        echo "$CAMERA_USERS"
    else
        echo "✅ No processes currently using camera"
    fi
else
    echo "⚠️  lsof not available, trying fuser..."
    if command -v fuser &> /dev/null; then
        for device in /dev/video*; do
            if [ -e "$device" ]; then
                USERS=$(sudo fuser $device 2>/dev/null)
                if [ -n "$USERS" ]; then
                    echo "⚠️  $device is being used by process(es): $USERS"
                fi
            fi
        done
    else
        echo "⚠️  Neither lsof nor fuser available"
    fi
fi
echo ""

# Check camera permissions
echo "3. Checking camera permissions..."
for device in /dev/video*; do
    if [ -e "$device" ]; then
        PERMS=$(ls -l $device)
        echo "   $PERMS"
    fi
done
echo ""

# Check if user is in video group
echo "4. Checking video group membership..."
if groups | grep -q video; then
    echo "✅ User is in 'video' group"
else
    echo "⚠️  User is NOT in 'video' group"
    echo "   To fix, run: sudo usermod -a -G video $USER"
    echo "   Then logout and login again"
fi
echo ""

# Check for common applications that might use camera
echo "5. Checking for common camera applications..."
APPS=("cheese" "guvcview" "vlc" "firefox" "chrome" "chromium" "skype" "zoom" "teams")
for app in "${APPS[@]}"; do
    if pgrep -x "$app" > /dev/null; then
        echo "⚠️  $app is running (PID: $(pgrep -x $app))"
    fi
done
echo ""

# Test camera with v4l2
echo "6. Testing camera capabilities..."
if command -v v4l2-ctl &> /dev/null; then
    echo "Camera devices:"
    v4l2-ctl --list-devices
    echo ""
    echo "Camera formats for /dev/video0:"
    v4l2-ctl -d /dev/video0 --list-formats-ext 2>/dev/null || echo "   Could not query camera"
else
    echo "⚠️  v4l2-ctl not installed"
    echo "   To install: sudo apt install v4l-utils"
fi
echo ""

echo "=========================="
echo "📋 Recommended Actions:"
echo "=========================="
echo ""
echo "If camera is in use:"
echo "  1. Close all browser tabs using camera"
echo "  2. Kill processes: sudo pkill -f 'firefox|chrome|chromium'"
echo "  3. Restart browser"
echo ""
echo "If permission denied:"
echo "  1. Add to video group: sudo usermod -a -G video \$USER"
echo "  2. Logout and login"
echo "  3. Try again"
echo ""
echo "If camera not working:"
echo "  1. Unplug and replug camera (if USB)"
echo "  2. Check dmesg: dmesg | grep video"
echo "  3. Restart computer"
echo ""
