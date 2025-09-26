#!/bin/bash

# PX4 Development Environment Setup for Linux
# Optimized for Ubuntu 24.04 and Debian-based systems

set -e

echo "🚁 Setting up PX4 Development Environment for Linux..."

# Detect distribution
if [ -f /etc/os-release ]; then
    . /etc/os-release
    OS=$NAME
    VER=$VERSION_ID
fi

echo "📦 Installing system dependencies..."
sudo apt-get update

# Essential build tools
sudo apt-get install -y \
    git \
    zip \
    qtcreator \
    cmake \
    build-essential \
    genromfs \
    ninja-build \
    exiftool \
    astyle \
    vim-common \
    gosu \
    wget \
    curl

# Python and pip
sudo apt-get install -y \
    python3-dev \
    python3-pip \
    python3-setuptools \
    python3-venv

# Java for jMAVSim
sudo apt-get install -y \
    openjdk-11-jdk \
    ant

# Simulation dependencies
sudo apt-get install -y \
    gazebo11 \
    libgazebo11-dev \
    libxml2-utils \
    libprotobuf-dev \
    libprotoc-dev \
    protobuf-compiler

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
bash ./Tools/setup/ubuntu.sh

echo """
✅ PX4 setup complete!

Next steps:
1. Source your virtual environment: source venv/bin/activate
2. Test the build: cd PX4-Autopilot && make px4_sitl_default
3. Run simulation: make px4_sitl_default gazebo

📚 Check docs/tutorials/01-getting-started.md for your first flight!
"""