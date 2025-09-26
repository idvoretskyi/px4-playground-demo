# Your First Autonomous Mission

Now that you have PX4 running, let's plan and execute your first autonomous flight mission!

## What is a Mission?

A mission is a series of waypoints that the drone follows automatically. Think of it as GPS navigation for drones - you set the destinations, and the autopilot handles the flying.

## Method 1: Python Scripting (Recommended for Learning)

### Using MAVSDK Python

The easiest way to get started is with Python. This method teaches you the core concepts without additional software.

```python
# examples/basic_missions/python_mission.py
import asyncio
from mavsdk import System

async def run():
    drone = System()
    await drone.connect(system_address="udp://:14540")

    # Wait for connection
    async for state in drone.core.connection_state():
        if state.is_connected:
            print("Connected to drone!")
            break

    # Arm and takeoff
    await drone.action.arm()
    await drone.action.takeoff()

    # Hover for 10 seconds
    await asyncio.sleep(10)

    # Land
    await drone.action.land()

if __name__ == "__main__":
    asyncio.run(run())
```

Run it:
```bash
# Start simulation first
./scripts/simulation/start_jmavsim.sh

# In another terminal
python3 examples/basic_missions/takeoff_hover_land.py
```

## Method 2: Command Line (Direct PX4 Control)

### Using PX4 Shell Commands

```bash
# In PX4 shell (after starting simulation)

# Arm the vehicle
commander arm

# Take off to 10 meters
commander takeoff

# Switch to mission mode
commander mode mission

# Or use offboard mode for manual waypoints
commander mode offboard
```

### Mission File Format

Create `examples/basic_missions/simple_square.mission` with waypoints:

```json
{
    "fileType": "Plan",
    "version": 1,
    "groundStation": "QGroundControl",
    "mission": {
        "items": [
            {
                "type": "takeoff",
                "coordinate": [47.398170, 8.543110, 10]
            },
            {
                "type": "waypoint",
                "coordinate": [47.398270, 8.543110, 10]
            },
            {
                "type": "waypoint",
                "coordinate": [47.398270, 8.543210, 10]
            },
            {
                "type": "waypoint",
                "coordinate": [47.398170, 8.543210, 10]
            },
            {
                "type": "land",
                "coordinate": [47.398170, 8.543110, 0]
            }
        ]
    }
}
```

## Method 3: QGroundControl (Optional Visual Interface)

QGroundControl provides a user-friendly GUI but requires additional software installation.

### Install QGroundControl (Optional)

**Download from:** https://qgroundControl.com/

QGroundControl is the "Google Maps" for drones - a visual interface for:
- Flight planning
- Real-time monitoring
- Parameter configuration
- Log analysis

### Create Visual Mission

1. **Start Simulation**
   ```bash
   ./scripts/simulation/start_gazebo.sh iris empty
   ```

2. **Connect QGroundControl**
   - QGroundControl should auto-connect to the simulator
   - You'll see vehicle status and telemetry data

3. **Plan Mission**
   - Click "Plan" tab
   - Click on map to add waypoints
   - Set altitude (recommended: 10-20 meters)
   - Click "Upload" to send mission to drone

4. **Execute Mission**
   - Switch to "Fly" tab
   - Click "Start Mission"
   - Watch your drone fly autonomously!

**Note:** Everything you can do in QGroundControl can also be done via Python scripts. The choice is yours!

## Understanding Mission Types

### Basic Mission Elements

1. **Takeoff**: Ascend to specified altitude
2. **Waypoint**: Fly to GPS coordinate
3. **Land**: Descend and land
4. **Loiter**: Hover at position
5. **Return to Launch**: Emergency return home

### Advanced Mission Commands

- **Change Speed**: Adjust flight velocity
- **Camera Trigger**: Take photos at waypoints
- **Delay**: Pause at waypoint
- **Set ROI**: Point camera at target

## Safety Features

### Geofencing
```bash
# Set maximum altitude (in meters)
param set GF_MAX_HOR_DIST 100

# Set maximum horizontal distance
param set GF_MAX_VER_DIST 50
```

### Failsafes
- **RC Loss**: Return to launch if controller disconnected
- **GPS Loss**: Switch to manual mode
- **Low Battery**: Automatic return and landing
- **Geofence Breach**: Stop and hover or return

## Mission Planning Best Practices

### For Beginners
1. **Start Small**: Single waypoint missions first
2. **Low Altitude**: 5-10 meters maximum
3. **Short Distance**: Stay within visual range
4. **Test in Simulation**: Always verify before real flight

### Environment Considerations
- **Wind**: Affects flight time and accuracy
- **Obstacles**: Plan clear flight paths
- **Landing Zone**: Ensure safe landing area
- **Emergency Landing**: Always have backup plans

## Debugging Mission Issues

### Common Problems

**Mission Won't Start:**
```bash
# Check if armed and in correct mode
commander status
commander arm
commander mode mission
```

**Waypoints Skipped:**
- Check GPS accuracy
- Verify waypoint acceptance radius
- Ensure sufficient altitude clearance

**Erratic Flight:**
- Check compass calibration
- Verify GPS fix quality
- Review parameter settings

### Log Analysis

```bash
# Generate flight logs
cd PX4-Autopilot
make px4_sitl_default gazebo

# Logs saved to: logs/
# Analyze with: https://logs.px4.io/
```

## Next Challenges

### Progressive Learning Path

1. ✅ **Simple Waypoint Mission** (you're here!)
2. 🎯 **Survey Pattern Mission** - Grid-based mapping
3. 📷 **Photo Mission** - Camera trigger integration
4. 🔄 **Multi-Vehicle Mission** - Swarm coordination
5. 🏗️ **Custom Mission Types** - Application-specific tasks

### Real-World Applications
- **Mapping**: Aerial photography and surveying
- **Inspection**: Infrastructure monitoring
- **Search & Rescue**: Pattern searches
- **Delivery**: Automated package transport
- **Agriculture**: Crop monitoring and spraying

Ready for more? Check out `docs/tutorials/03-advanced-simulation.md`!