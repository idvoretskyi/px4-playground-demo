#!/usr/bin/env python3
"""
Simple Waypoint Mission

Demonstrates how to:
1. Upload waypoints to the drone
2. Execute autonomous mission
3. Monitor mission progress

Requirements:
- PX4 SITL simulation running
- MAVSDK-Python: pip install mavsdk
"""

import asyncio
from mavsdk import System
from mavsdk.mission import MissionItem, MissionPlan

async def run():
    """Execute a simple 4-waypoint square mission"""

    # Connect to drone
    drone = System()
    await drone.connect(system_address="udp://:14540")

    print("🔌 Waiting for connection...")
    async for state in drone.core.connection_state():
        if state.is_connected:
            print("✅ Connected!")
            break

    print("🛰️ Waiting for GPS fix...")
    async for health in drone.telemetry.health():
        if health.is_global_position_ok and health.is_home_position_ok:
            print("✅ GPS ready!")
            break

    # Get current position as reference
    async for position in drone.telemetry.position():
        print(f"📍 Current position: {position.latitude_deg:.6f}, {position.longitude_deg:.6f}")
        start_lat = position.latitude_deg
        start_lon = position.longitude_deg
        break

    # Create mission waypoints (small square pattern)
    offset = 0.0001  # ~11 meters
    altitude = 10.0  # meters

    mission_items = [
        # Takeoff
        MissionItem(
            start_lat, start_lon, altitude,
            10,  # speed m/s
            True,  # is_fly_through
            float('nan'), float('nan'), float('nan'), float('nan'),
            MissionItem.CameraAction.NONE,
            float('nan'),
            float('nan'),
            MissionItem.VehicleAction.NONE
        ),

        # Waypoint 1: North
        MissionItem(
            start_lat + offset, start_lon, altitude,
            10, True, float('nan'), float('nan'), float('nan'), float('nan'),
            MissionItem.CameraAction.NONE, float('nan'), float('nan'),
            MissionItem.VehicleAction.NONE
        ),

        # Waypoint 2: Northeast
        MissionItem(
            start_lat + offset, start_lon + offset, altitude,
            10, True, float('nan'), float('nan'), float('nan'), float('nan'),
            MissionItem.CameraAction.NONE, float('nan'), float('nan'),
            MissionItem.VehicleAction.NONE
        ),

        # Waypoint 3: East
        MissionItem(
            start_lat, start_lon + offset, altitude,
            10, True, float('nan'), float('nan'), float('nan'), float('nan'),
            MissionItem.CameraAction.NONE, float('nan'), float('nan'),
            MissionItem.VehicleAction.NONE
        ),

        # Return to start and land
        MissionItem(
            start_lat, start_lon, altitude,
            10, False, float('nan'), float('nan'), float('nan'), float('nan'),
            MissionItem.CameraAction.NONE, float('nan'), float('nan'),
            MissionItem.VehicleAction.NONE
        )
    ]

    mission_plan = MissionPlan(mission_items)

    # Upload mission
    print("📤 Uploading mission...")
    await drone.mission.upload_mission(mission_plan)
    print("✅ Mission uploaded!")

    # Arm drone
    print("🔧 Arming...")
    await drone.action.arm()

    # Start mission
    print("🚁 Starting mission...")
    await drone.mission.start_mission()

    # Monitor mission progress
    print("📊 Monitoring mission progress:")
    async for mission_progress in drone.mission.mission_progress():
        print(f"  Progress: {mission_progress.current}/{mission_progress.total} waypoints")

        if mission_progress.current == mission_progress.total:
            print("✅ Mission completed!")
            break

    # Land if not already landing
    print("🛬 Ensuring safe landing...")
    await drone.action.land()

    print("🏁 Mission finished!")

if __name__ == "__main__":
    print("🗺️ Simple Waypoint Mission")
    print("📋 Flying a small square pattern")
    print("⚠️ Ensure PX4 SITL is running!")
    print()

    asyncio.run(run())