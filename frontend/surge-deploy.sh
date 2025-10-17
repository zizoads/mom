#!/bin/bash
cd frontend
npm run build
npx surge .next --domain harmoniya-next.surge.sh