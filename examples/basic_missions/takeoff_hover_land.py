#!/usr/bin/env python3
"""
Basic PX4 Mission: Takeoff, Hover, Land

This is your first Python script for controlling a PX4 drone.
It demonstrates the fundamental flight operations.

Requirements:
- PX4 SITL simulation running
- MAVSDK-Python installed: pip install mavsdk
"""

import asyncio
from mavsdk import System

async def run():
    """Execute basic takeoff, hover, land sequence"""

    # Create drone connection
    drone = System()
    print("🔌 Connecting to drone...")
    await drone.connect(system_address="udp://:14540")

    # Wait for drone connection
    print("⏳ Waiting for connection...")
    async for state in drone.core.connection_state():
        if state.is_connected:
            print("✅ Connected to drone!")
            break

    # Check GPS fix
    print("🛰️ Waiting for GPS fix...")
    async for health in drone.telemetry.health():
        if health.is_global_position_ok and health.is_home_position_ok:
            print("✅ GPS fix acquired!")
            break

    # Arm the drone
    print("🔧 Arming drone...")
    await drone.action.arm()

    # Set takeoff altitude (meters)
    takeoff_altitude = 5.0
    print(f"🚁 Taking off to {takeoff_altitude}m...")
    await drone.action.set_takeoff_altitude(takeoff_altitude)
    await drone.action.takeoff()

    # Wait for takeoff to complete
    print("⏳ Waiting for takeoff...")
    await asyncio.sleep(10)

    # Hover and monitor position
    print("🎯 Hovering for 10 seconds...")
    hover_start = asyncio.get_event_loop().time()

    while asyncio.get_event_loop().time() - hover_start < 10:
        # Get current position
        async for position in drone.telemetry.position():
            altitude = round(position.relative_altitude_m, 1)
            print(f"  Altitude: {altitude}m", end='\r')
            break
        await asyncio.sleep(1)

    print("\n")

    # Land the drone
    print("🛬 Landing...")
    await drone.action.land()

    # Wait for landing
    print("⏳ Waiting for landing...")
    async for flight_mode in drone.telemetry.flight_mode():
        if flight_mode == "LAND":
            break

    # Wait a bit more to ensure complete landing
    await asyncio.sleep(10)

    print("✅ Mission complete!")

    # Optional: Disarm (usually automatic after landing)
    try:
        await drone.action.disarm()
        print("🔓 Drone disarmed")
    except Exception as e:
        print(f"ℹ️ Auto-disarm: {e}")

if __name__ == "__main__":
    print("🚁 Starting Basic PX4 Mission")
    print("📋 Mission: Takeoff → Hover → Land")
    print("⚠️ Make sure PX4 SITL simulation is running!")
    print()

    # Run the mission
    asyncio.run(run())