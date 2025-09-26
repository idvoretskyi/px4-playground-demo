#!/bin/bash

# Start PX4 SITL with Gazebo simulation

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

# Default vehicle and world
VEHICLE=${1:-iris}
WORLD=${2:-empty}

echo "🚁 Starting PX4 SITL with Gazebo..."
echo "Vehicle: $VEHICLE"
echo "World: $WORLD"
echo ""
echo "📖 Available vehicles: iris, iris_fpv, typhoon_h480, plane, standard_vtol"
echo "📖 Available worlds: empty, baylands, ksql_airport, mcmillan_airfield, sonoma_raceway, warehouse"
echo ""
echo "🎮 Once running, you can:"
echo "  - Use QGroundControl to plan missions"
echo "  - Use commander commands in PX4 shell"
echo "  - Run custom scripts from examples/"
echo ""

make px4_sitl_default gazebo_${VEHICLE}__${WORLD}