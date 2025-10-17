#!/bin/bash
# Install DigitalOcean CLI
snap install doctl

# Deploy to DigitalOcean Functions
doctl serverless deploy backend