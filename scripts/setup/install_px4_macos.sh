#!/bin/bash

# PX4 Development Environment Setup for macOS
# Optimized for Apple Silicon Macs

set -e

echo "🚁 Setting up PX4 Development Environment for macOS (Apple Silicon)..."

# Verify Apple Silicon
if [[ $(uname -m) == "arm64" ]]; then
    echo "✅ Detected Apple Silicon Mac"
    ARCH="arm64"
else
    echo "⚠️ Warning: This script is optimized for Apple Silicon Macs"
    echo "    Intel Macs may work but are not officially supported"
    ARCH="x86_64"
fi

# Install Homebrew if not present
if ! command -v brew &> /dev/null; then
    echo "📦 Installing Homebrew..."
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
fi

echo "📦 Installing dependencies via Homebrew..."
brew install \
    cmake \
    ninja \
    python3 \
    git \
    wget \
    ant \
    openjdk \
    gcc-arm-embedded

# Create Python virtual environment
echo "🐍 Setting up Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Install Python packages
pip3 install --upgrade pip
pip3 install \
    pyserial \
    empy \
    toml \
    numpy \
    pandas \
    jinja2 \
    pyyaml \
    pyros-genmsg \
    packaging \
    kconfiglib \
    jsonschema \
    future \
    pymavlink \
    pyulog

echo "📥 Cloning PX4-Autopilot repository..."
if [ ! -d "PX4-Autopilot" ]; then
    git clone https://github.com/PX4/PX4-Autopilot.git --recursive
else
    echo "PX4-Autopilot already exists, updating..."
    cd PX4-Autopilot
    git pull
    git submodule update --init --recursive
    cd ..
fi

echo "🔧 Running PX4 setup script..."
cd PX4-Autopilot
bash ./Tools/setup/macos.sh

echo """
✅ PX4 setup complete!

Next steps:
1. Source your virtual environment: source venv/bin/activate
2. Test the build: cd PX4-Autopilot && make px4_sitl_default
3. Run simulation: make px4_sitl_default gazebo

📚 Check docs/tutorials/01-getting-started.md for your first flight!
"""