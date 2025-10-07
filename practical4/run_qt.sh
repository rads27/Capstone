#!/bin/bash

# Wrapper to run Qt countdown timer without snap library conflicts

# Clear environment variables that might point to snap
unset GTK_PATH
unset QT_QPA_PLATFORMTHEME
unset LD_LIBRARY_PATH

# Force system libraries
export LD_LIBRARY_PATH=/usr/lib/x86_64-linux-gnu:/lib/x86_64-linux-gnu
export QT_QPA_PLATFORM_PLUGIN_PATH=/usr/lib/x86_64-linux-gnu/qt5/plugins

# Get the directory of this script
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Run the Qt timer
"$DIR/countdown_timer_qt" "$@"
