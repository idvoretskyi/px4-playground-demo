#!/bin/bash

# Start PX4 SITL with jMAVSim (lightweight simulator)

set -e

# Check if PX4-Autopilot exists
if [ ! -d "PX4-Autopilot" ]; then
    echo "❌ PX4-Autopilot directory not found!"
    echo "Run scripts/setup/install_px4_[macos|linux].sh first"
    exit 1
fi

# Activate Python environment if it exists
if [ -d "venv" ]; then
    echo "🐍 Activating Python virtual environment..."
    source venv/bin/activate
fi

cd PX4-Autopilot

echo "🚁 Starting PX4 SITL with jMAVSim..."
echo ""
echo "📖 jMAVSim is a lightweight Java-based simulator"
echo "📖 It's faster than Gazebo but less feature-rich"
echo "📖 Perfect for basic flight testing and development"
echo ""
echo "🎮 Once running, you can:"
echo "  - Use QGroundControl to plan missions"
echo "  - Type 'help' in PX4 shell for commands"
echo "  - Try 'commander takeoff' for basic flight"
echo ""

make px4_sitl_default jmavsim