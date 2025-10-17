#!/bin/bash
# Install Tencent Cloud CLI
pip install tccli

# Configure CLI
tccli configure set secretId $TENCENT_SECRET_ID
tccli configure set secretKey $TENCENT_SECRET_KEY
tccli configure set region ap-guangzhou

# Deploy to Cloud Function
tccli scf CreateFunction --FunctionName harmoniya-backend --Runtime Python3.9 --Handler app.main.handler --CodeZipFile backend.zip