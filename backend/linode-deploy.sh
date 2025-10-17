#!/bin/bash
# Install Linode CLI
pip install linode-cli

# Deploy to Linode Cloud Function
linode-cli functions function-create --label harmoniya-backend --region us-east --runtime python3.9 --handler app.main.handler