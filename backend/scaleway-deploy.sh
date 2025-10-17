#!/bin/bash
# Install Scaleway CLI
curl -o /usr/local/bin/scw -L "https://github.com/scaleway/scaleway-cli/releases/download/v2.5.0/scw-linux-amd64"
chmod +x /usr/local/bin/scw

# Deploy to Scaleway Cloud Function
scw function function create name=harmoniya-backend runtime=python3.9 handler=app.main.handler