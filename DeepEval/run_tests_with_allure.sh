#!/bin/bash

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}=================================${NC}"
echo -e "${BLUE}Running Safety Tests with Allure${NC}"
echo -e "${BLUE}=================================${NC}\n"

# Step 1: Run tests
echo -e "${YELLOW}📝 Step 1: Running tests with Allure reporting...${NC}"
python -m pytest tests/test_safety.py -v --alluredir=allure-results

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ Tests passed!${NC}\n"
else
    echo -e "${RED}❌ Tests failed!${NC}\n"
    exit 1
fi

# Step 2: Generate report
echo -e "${YELLOW}📊 Step 2: Generating Allure HTML report...${NC}"
allure generate allure-results -o allure-report --clean

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ Report generated!${NC}\n"
else
    echo -e "${RED}❌ Failed to generate report!${NC}\n"
    exit 1
fi

# Step 3: Open report
echo -e "${YELLOW}🌐 Step 3: Opening report in browser...${NC}"
allure open allure-report

echo -e "\n${GREEN}=================================${NC}"
echo -e "${GREEN}✅ All done! Report is opening...${NC}"
echo -e "${GREEN}=================================${NC}"
