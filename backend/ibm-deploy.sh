#!/bin/bash
# Install IBM Cloud CLI
curl -sL https://ibm.biz/idt-installer | bash

# Deploy to Cloud Function
ibmcloud fn action create harmoniya-backend app/main.py --kind python:3.9