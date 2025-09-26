#!/usr/bin/env python3
"""
PX4 Telemetry Monitor

Real-time monitoring of drone telemetry data.
Great for understanding what data is available and learning MAVLink communication.

Requirements:
- PX4 SITL simulation running
- MAVSDK-Python: pip install mavsdk
"""

import asyncio
import datetime
from mavsdk import System

class TelemetryMonitor:
    def __init__(self):
        self.drone = System()
        self.running = True

    async def connect(self):
        """Connect to the drone"""
        print("🔌 Connecting to drone...")
        await self.drone.connect(system_address="udp://:14540")

        async for state in self.drone.core.connection_state():
            if state.is_connected:
                print("✅ Connected to drone!")
                break

    async def monitor_position(self):
        """Monitor GPS position and altitude"""
        print("\n📍 GPS Position Monitor:")
        async for position in self.drone.telemetry.position():
            if not self.running:
                break

            timestamp = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"  {timestamp} | Lat: {position.latitude_deg:.6f}° | "
                  f"Lon: {position.longitude_deg:.6f}° | "
                  f"Alt: {position.relative_altitude_m:.1f}m")

            await asyncio.sleep(1)

    async def monitor_attitude(self):
        """Monitor drone attitude (orientation)"""
        print("\n🎯 Attitude Monitor:")
        async for attitude in self.drone.telemetry.attitude_euler():
            if not self.running:
                break

            timestamp = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"  {timestamp} | Roll: {attitude.roll_deg:.1f}° | "
                  f"Pitch: {attitude.pitch_deg:.1f}° | "
                  f"Yaw: {attitude.yaw_deg:.1f}°")

            await asyncio.sleep(1)

    async def monitor_velocity(self):
        """Monitor drone velocity"""
        print("\n🚀 Velocity Monitor:")
        async for velocity in self.drone.telemetry.velocity_ned():
            if not self.running:
                break

            timestamp = datetime.datetime.now().strftime("%H:%M:%S")
            speed = (velocity.north_m_s**2 + velocity.east_m_s**2 + velocity.down_m_s**2)**0.5
            print(f"  {timestamp} | Speed: {speed:.1f} m/s | "
                  f"N: {velocity.north_m_s:.1f} | "
                  f"E: {velocity.east_m_s:.1f} | "
                  f"D: {velocity.down_m_s:.1f}")

            await asyncio.sleep(1)

    async def monitor_battery(self):
        """Monitor battery status"""
        print("\n🔋 Battery Monitor:")
        async for battery in self.drone.telemetry.battery():
            if not self.running:
                break

            timestamp = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"  {timestamp} | Remaining: {battery.remaining_percent:.1f}% | "
                  f"Voltage: {battery.voltage_v:.1f}V")

            await asyncio.sleep(5)  # Battery updates less frequently

    async def monitor_flight_mode(self):
        """Monitor flight mode changes"""
        print("\n✈️ Flight Mode Monitor:")
        async for flight_mode in self.drone.telemetry.flight_mode():
            if not self.running:
                break

            timestamp = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"  {timestamp} | Mode: {flight_mode}")

    async def monitor_armed_state(self):
        """Monitor armed/disarmed state"""
        print("\n🔧 Armed State Monitor:")
        async for armed in self.drone.telemetry.armed():
            if not self.running:
                break

            timestamp = datetime.datetime.now().strftime("%H:%M:%S")
            state = "ARMED" if armed else "DISARMED"
            print(f"  {timestamp} | State: {state}")

    async def run_monitor(self, duration=60):
        """Run telemetry monitoring for specified duration"""
        await self.connect()

        # Start all monitoring tasks
        tasks = [
            asyncio.create_task(self.monitor_position()),
            asyncio.create_task(self.monitor_attitude()),
            asyncio.create_task(self.monitor_velocity()),
            asyncio.create_task(self.monitor_battery()),
            asyncio.create_task(self.monitor_flight_mode()),
            asyncio.create_task(self.monitor_armed_state()),
        ]

        # Run for specified duration
        await asyncio.sleep(duration)

        # Stop monitoring
        self.running = False

        # Cancel all tasks
        for task in tasks:
            task.cancel()

        print(f"\n🏁 Monitoring stopped after {duration} seconds")

async def main():
    """Main monitoring function"""
    print("📊 PX4 Telemetry Monitor")
    print("🔍 Real-time drone data monitoring")
    print("⚠️ Make sure PX4 SITL is running!")
    print("ℹ️ Monitoring will run for 60 seconds")
    print("ℹ️ Press Ctrl+C to stop early")
    print("="*50)

    monitor = TelemetryMonitor()

    try:
        await monitor.run_monitor(duration=60)
    except KeyboardInterrupt:
        print("\n⏹️ Monitoring stopped by user")
        monitor.running = False

if __name__ == "__main__":
    asyncio.run(main())