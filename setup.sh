#!/bin/bash

# setup.sh - Environment setup script for Linux/macOS

set -e

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${YELLOW}======================================${NC}"
echo -e "${YELLOW}Environment Setup Script${NC}"
echo -e "${YELLOW}======================================${NC}"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Python 3 is not installed. Please install Python 3.8 or higher.${NC}"
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo -e "${GREEN}✓ Python version: ${PYTHON_VERSION}${NC}"

# Create external virtual environment in system location
VENV_DIR="${HOME}/.venv_$(date +%s)"
echo -e "${YELLOW}Creating virtual environment at: ${VENV_DIR}${NC}"
python3 -m venv "${VENV_DIR}"

# Activate virtual environment
echo -e "${YELLOW}Activating virtual environment...${NC}"
source "${VENV_DIR}/bin/activate"

# Upgrade pip
echo -e "${YELLOW}Upgrading pip...${NC}"
pip install --upgrade pip setuptools wheel

# Install dependencies from requirements.txt
echo -e "${YELLOW}Installing dependencies from requirements.txt...${NC}"
pip install -r requirements.txt

# Create logs directory
mkdir -p logs

# Display environment information
echo -e "${GREEN}======================================${NC}"
echo -e "${GREEN}Environment Setup Complete!${NC}"
echo -e "${GREEN}======================================${NC}"
echo -e "${GREEN}Virtual Environment: ${VENV_DIR}${NC}"
echo -e "${GREEN}Python Version: $(python --version)${NC}"
echo -e "${GREEN}Pip Version: $(pip --version)${NC}"
echo -e "${YELLOW}To activate the environment, run:${NC}"
echo -e "${YELLOW}source ${VENV_DIR}/bin/activate${NC}"
