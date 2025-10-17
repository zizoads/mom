#!/bin/bash
# Install Hetzner CLI
pip install hcloud

# Deploy to Hetzner Cloud Function
hcloud server create --name harmoniya-backend --type cx11 --image ubuntu-20.04