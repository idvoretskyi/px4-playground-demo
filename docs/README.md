# PX4 Playground Documentation

Welcome to the comprehensive documentation for the PX4 Playground Demo project.

## 📚 Documentation Structure

This documentation is organized to support progressive learning from complete beginner to advanced PX4 developer.

### Getting Started
- **[01-getting-started.md](tutorials/01-getting-started.md)** - Complete beginner setup and first flight
- **[02-first-mission.md](tutorials/02-first-mission.md)** - Your first autonomous mission

### Reference Materials
- **[references/](references/)** - Technical references, API docs, and advanced topics

## 🎯 Learning Path

### 1. Complete Beginner (Start Here)
- Read `tutorials/01-getting-started.md`
- Run the setup script for your platform
- Try your first simulation flight
- Execute basic commander commands

### 2. Mission Planning
- Work through `tutorials/02-first-mission.md`
- Learn waypoint navigation
- Understand mission structure
- Try the Python examples in `examples/basic_missions/`

### 3. Python Programming
- Study `examples/basic_missions/takeoff_hover_land.py`
- Progress to `examples/basic_missions/simple_waypoint.py`
- Explore `examples/mavlink_demos/telemetry_monitor.py`
- Learn MAVSDK patterns and MAVLink communication

### 4. Advanced Topics
- Custom PX4 modules in `examples/custom_modules/`
- Vehicle configuration in `configs/vehicles/`
- Custom simulation worlds in `configs/worlds/`
- Parameter tuning in `configs/params/`

## 🔧 Key Concepts

### Simulation Environments
- **jMAVSim**: Lightweight, fast startup, ideal for learning
- **Gazebo**: Full 3D physics, realistic environments, comprehensive testing

### Python Integration
- **MAVSDK-Python**: High-level async/await drone control
- **Connection Pattern**: Always `"udp://:14540"` for SITL simulation
- **Safety Checks**: GPS health and connection state validation
- **Virtual Environment**: Isolated Python package management

### Development Workflow
1. **Setup**: Run platform-specific installation script
2. **Validate**: Use `scripts/utilities/quick_test.sh`
3. **Simulate**: Start jMAVSim or Gazebo
4. **Control**: Use commander commands or Python scripts
5. **Iterate**: Modify examples and test changes

## 🚁 Common Commands Quick Reference

### Starting Simulation
```bash
# Lightweight simulation (recommended for learning)
./scripts/simulation/start_jmavsim.sh

# Full 3D simulation with physics
./scripts/simulation/start_gazebo.sh iris empty
```

### Basic Flight Commands (in PX4 shell)
```bash
commander takeoff        # Take off to default altitude
commander land          # Land at current position
commander return        # Return to launch position
param show SYS_AUTOSTART # Show current vehicle configuration
```

### Python Examples
```bash
# Activate virtual environment first
source venv/bin/activate

# Basic flight pattern
python3 examples/basic_missions/takeoff_hover_land.py

# Autonomous waypoint mission
python3 examples/basic_missions/simple_waypoint.py

# Real-time telemetry monitoring
python3 examples/mavlink_demos/telemetry_monitor.py
```

## 🛠️ Troubleshooting

### Common Issues
- **Build errors**: Run `./scripts/utilities/quick_test.sh` to diagnose
- **Python import errors**: Ensure virtual environment is activated
- **Connection timeouts**: Start simulator before running Python scripts
- **GPS failures**: Wait for GPS health checks to pass in examples

### Platform-Specific Notes
- **macOS**: Optimized for Apple Silicon, uses Homebrew for dependencies
- **Linux**: Tested on Ubuntu 24.04, uses apt package manager
- **Virtual Environment**: Always use `venv/` for Python package isolation

## 📖 External Resources

- [PX4 User Guide](https://docs.px4.io/) - Official PX4 documentation
- [MAVSDK Documentation](https://mavsdk.mavlink.io/) - Python SDK reference
- [MAVLink Protocol](https://mavlink.io/) - Communication protocol specification
- [QGroundControl](https://qgroundcontrol.com/) - Ground control station software

## 🎓 Educational Philosophy

This project prioritizes:
- **Safety First**: Simulation-only environment prevents hardware damage
- **Progressive Learning**: Each example builds on the previous
- **Clear Documentation**: Explains "why" not just "how"
- **Hands-on Practice**: Learn by doing, not just reading
- **Real-world Relevance**: Examples translate to actual drone operations

## 📁 File Organization

```
docs/
├── README.md              # This overview document
├── tutorials/             # Step-by-step learning guides
│   ├── 01-getting-started.md
│   └── 02-first-mission.md
└── references/            # Technical reference materials
```

## 🤝 Contributing to Documentation

When adding new documentation:
- Follow the progressive learning structure
- Include practical examples with code
- Test all commands and scripts before documenting
- Use clear, beginner-friendly language
- Add visual indicators (emojis) for better readability

---

**Ready to start learning?** Begin with [Getting Started](tutorials/01-getting-started.md) and take your first virtual flight!