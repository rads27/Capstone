#!/bin/bash
# Run countdown timer with system libraries (avoid snap conflicts)

unset GTK_PATH
unset LD_LIBRARY_PATH

export LD_LIBRARY_PATH=/usr/lib/x86_64-linux-gnu:/lib/x86_64-linux-gnu
export LD_PRELOAD=""

cd "$(dirname "$0")"
exec ./countdown_timer "$@"
