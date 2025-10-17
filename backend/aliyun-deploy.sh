#!/bin/bash
# Install Alibaba Cloud CLI
curl -O https://aliyuncli.alicdn.com/aliyun-cli-linux-latest-amd64.tgz
tar -xzf aliyun-cli-linux-latest-amd64.tgz
sudo mv aliyun /usr/local/bin/

# Configure CLI
aliyun configure set --profile default --region cn-hangzhou --access-key-id $ALIYUN_ACCESS_KEY_ID --access-key-secret $ALIYUN_ACCESS_KEY_SECRET

# Deploy to Function Compute
aliyun fc CreateFunction --service-name harmoniya-service --function-name harmoniya-backend --runtime python3.9 --handler app.main.handler --code '{"zipFile":"'$(base64 -w 0 backend.zip)'"}'