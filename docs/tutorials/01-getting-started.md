# Getting Started with PX4 Playground

Welcome to your PX4 learning journey! This guide will take you from zero knowledge to flying your first simulated drone.

## What is PX4?

PX4 is an open-source autopilot software that powers drones, planes, and other autonomous vehicles. It handles:
- **Flight control**: Keeping the drone stable and following commands
- **Mission planning**: Flying predetermined routes
- **Safety features**: Return-to-home, geofencing, failsafes
- **Communication**: Connecting to ground control stations

## Quick Start (5 minutes)

### Step 1: Install Everything

**macOS (Apple Silicon):**
```bash
chmod +x scripts/setup/install_px4_macos.sh
./scripts/setup/install_px4_macos.sh
```

**Linux (Ubuntu 24.04):**
```bash
chmod +x scripts/setup/install_px4_linux.sh
./scripts/setup/install_px4_linux.sh
```

This installs:
- PX4 autopilot software
- Gazebo 3D simulator
- jMAVSim lightweight simulator
- Development tools

### Step 2: Your First Flight

```bash
# Start the simulator (choose one)
chmod +x scripts/simulation/start_jmavsim.sh
./scripts/simulation/start_jmavsim.sh  # Lightweight, faster startup

# OR
chmod +x scripts/simulation/start_gazebo.sh
./scripts/simulation/start_gazebo.sh   # Full 3D physics simulation
```

### Step 3: Take Off!

Once the simulator starts, you'll see a PX4 command prompt. Try these commands:

```bash
# Basic flight commands
commander takeoff    # Take off to 2.5m altitude
commander land       # Land at current position

# Check status
commander status     # System status
listener sensor_gps  # GPS data stream
```

## Understanding the Simulation

### What You'll See

**jMAVSim**: A simple 2D window with a quadcopter icon
**Gazebo**: A full 3D world with realistic physics

### Key Components Running

1. **PX4 Autopilot**: The brain making flight decisions
2. **Simulator**: Physics engine modeling the drone
3. **MAVLink**: Communication protocol between components
4. **Ground Control**: (Optional) QGroundControl for mission planning

## Next Steps

### Learning Path
1. ✅ **Complete this guide** - Get simulation running
2. 🗺️ **Plan your first mission** - Waypoint navigation (tutorial 02)
3. 🐍 **Try Python scripting** - Automated flight control
4. 🔧 **Customize parameters** - Tune flight behavior

### Optional Tools

#### QGroundControl (Visual Mission Planning)
QGroundControl provides a user-friendly GUI for mission planning, but it's not required. You can do everything via Python scripts and command line.

**Install if you want visual mission planning:**
- Download from: https://qgroundcontrol.com/
- Automatically connects to PX4 simulation
- Great for beginners who prefer point-and-click interfaces

**Skip if you prefer:**
- Command-line workflows
- Python-only development
- Minimal tool setup

### Explore Examples
- `examples/basic_missions/` - Simple flight patterns
- `examples/mavlink_demos/` - Communication examples
- `examples/custom_modules/` - Advanced modifications

## Troubleshooting

### Common Issues

**"Command not found" errors:**
```bash
source venv/bin/activate  # Activate Python environment
```

**Gazebo won't start:**
```bash
# Try jMAVSim first (lighter weight)
./scripts/simulation/start_jmavsim.sh
```

**Build errors:**
```bash
cd PX4-Autopilot
make clean
make px4_sitl_default
```

### System Requirements

**Minimum (jMAVSim):**
- 4GB RAM
- Any modern CPU
- Basic graphics

**Recommended (Gazebo):**
- 8GB+ RAM
- Dedicated graphics preferred
- SSD storage

## Understanding Flight Modes

PX4 has several flight modes you'll encounter:

- **Manual**: Direct pilot control
- **Stabilized**: Autopilot assists with stability
- **Position**: GPS-based position hold
- **Mission**: Follows pre-planned waypoints
- **Return**: Automatic return to launch point

## What's Next?

Now that you have the basics running, explore:

1. **Mission Planning**: Use QGroundControl to create flight paths
2. **Parameter Tuning**: Adjust how your drone flies
3. **Custom Applications**: Write Python scripts to control the drone
4. **Advanced Simulation**: Try different vehicles and environments

Check out `docs/tutorials/02-first-mission.md` for your next challenge!