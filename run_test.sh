#!/bin/bash

# run_test.sh - Test runner script for Linux/macOS

set -e

# Color codes
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo -e "${YELLOW}======================================${NC}"
echo -e "${YELLOW}Running Tests${NC}"
echo -e "${YELLOW}======================================${NC}"

# Check if virtual environment is activated
if [ -z "$VIRTUAL_ENV" ]; then
    echo -e "${RED}Virtual environment is not activated.${NC}"
    echo -e "${YELLOW}Please activate it first using: source setup.sh${NC}"
    exit 1
fi

# Create logs directory
mkdir -p logs

# Run tests
echo -e "${YELLOW}Executing test cases...${NC}"

# Run all test files
python tests/case_1.py >> logs/test_run.log 2>&1 && echo -e "${GREEN}✓ case_1.py passed${NC}" || echo -e "${RED}✗ case_1.py failed${NC}"
python tests/case_2.py >> logs/test_run.log 2>&1 && echo -e "${GREEN}✓ case_2.py passed${NC}" || echo -e "${RED}✗ case_2.py failed${NC}"
python tests/case_3.py >> logs/test_run.log 2>&1 && echo -e "${GREEN}✓ case_3.py passed${NC}" || echo -e "${RED}✗ case_3.py failed${NC}"

echo -e "${GREEN}======================================${NC}"
echo -e "${GREEN}Test execution complete!${NC}"
echo -e "${GREEN}======================================${NC}"
echo -e "${YELLOW}Results written to: logs/test_run.log${NC}"
