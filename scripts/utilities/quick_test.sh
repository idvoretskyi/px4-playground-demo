#!/bin/bash

# Quick PX4 Environment Test
# Verifies that everything is set up correctly

set -e

echo "🧪 PX4 Playground Quick Test"
echo "============================"

# Check if PX4-Autopilot exists
if [ ! -d "PX4-Autopilot" ]; then
    echo "❌ PX4-Autopilot directory not found!"
    echo "📋 Run setup script first: ./scripts/setup/install_px4_[macos|linux].sh"
    exit 1
fi
echo "✅ PX4-Autopilot directory found"

# Check Python virtual environment
if [ -d "venv" ]; then
    echo "✅ Python virtual environment found"
    source venv/bin/activate
else
    echo "⚠️ No virtual environment found (this is okay for system installs)"
fi

# Check Python dependencies
echo "🐍 Checking Python dependencies..."
python3 -c "import numpy, pandas, pymavlink; print('✅ Core Python packages available')" 2>/dev/null || {
    echo "❌ Missing Python dependencies"
    echo "📋 Install with: pip3 install numpy pandas pymavlink"
    exit 1
}

# Test MAVSDK if available
python3 -c "import mavsdk; print('✅ MAVSDK available')" 2>/dev/null || {
    echo "⚠️ MAVSDK not found (needed for Python examples)"
    echo "📋 Install with: pip3 install mavsdk"
}

# Check if we can build PX4
echo "🔨 Testing PX4 build..."
cd PX4-Autopilot

# Quick build test (just configure, don't build everything)
if make px4_sitl_default --dry-run >/dev/null 2>&1; then
    echo "✅ PX4 build system configured correctly"
else
    echo "❌ PX4 build system not working"
    echo "📋 Try: cd PX4-Autopilot && make clean && make px4_sitl_default"
    exit 1
fi

cd ..

# Check Gazebo (if on Linux)
if command -v gazebo >/dev/null 2>&1; then
    echo "✅ Gazebo simulation available"
elif [[ "$OSTYPE" == "darwin"* ]]; then
    echo "ℹ️ Gazebo check skipped on macOS (may require manual install)"
else
    echo "⚠️ Gazebo not found"
    echo "📋 Install with: sudo apt-get install gazebo11 libgazebo11-dev"
fi

# Check Java for jMAVSim
if command -v java >/dev/null 2>&1; then
    echo "✅ Java available for jMAVSim"
else
    echo "⚠️ Java not found"
    echo "📋 jMAVSim may not work without Java"
fi

echo ""
echo "🎉 Quick test completed!"
echo ""
echo "🚀 Ready to start? Try:"
echo "   ./scripts/simulation/start_jmavsim.sh"
echo ""
echo "📚 Next steps:"
echo "   1. Read docs/tutorials/01-getting-started.md"
echo "   2. Try examples/basic_missions/"
echo "   3. Install QGroundControl for visual mission planning"