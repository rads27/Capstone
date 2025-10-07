#!/bin/bash
# Reset USB camera to fix UVC probe errors

echo "🔄 Resetting ROG EYE S camera..."

# Find the USB bus and device number
BUS_DEV=$(lsusb | grep "ROG EYE S\|0b05:19c0" | head -1 | awk '{print $2,$4}' | tr -d ':')

if [ -z "$BUS_DEV" ]; then
    echo "❌ Camera not found in lsusb output"
    exit 1
fi

BUS=$(echo $BUS_DEV | cut -d' ' -f1)
DEV=$(echo $BUS_DEV | cut -d' ' -f2)

echo "Found camera at Bus $BUS Device $DEV"

# Reset the device
if [ -w "/dev/bus/usb/$BUS/$DEV" ]; then
    echo "Resetting USB device..."
    sudo usbreset "/dev/bus/usb/$BUS/$DEV" 2>/dev/null || echo "usbreset not found, trying alternative..."
else
    echo "Unbinding and rebinding USB device..."
    # Alternative method
    DEVICE_PATH="/sys/bus/usb/devices/$BUS-2"
    if [ -d "$DEVICE_PATH" ]; then
        echo "$BUS-2" | sudo tee /sys/bus/usb/drivers/usb/unbind > /dev/null
        sleep 2
        echo "$BUS-2" | sudo tee /sys/bus/usb/drivers/usb/bind > /dev/null
        sleep 1
    fi
fi

sleep 2
echo "✅ Reset complete. Try accessing camera now."
echo ""
echo "If this doesn't work, try:"
echo "1. Restart your computer"
echo "2. Update your kernel (camera driver)"
echo "3. Use a different camera"
