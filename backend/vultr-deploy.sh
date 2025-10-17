#!/bin/bash
# Install Vultr CLI
pip install vultr-cli

# Deploy to Vultr Cloud Function
vultr function create --name harmoniya-backend --region ewr --runtime python3.9 --handler app.main.handler