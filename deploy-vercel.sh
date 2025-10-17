#!/bin/bash

# Harmoniya Vercel Deployment Script
# هذا السكربت يقوم بنشر المشروع على Vercel

set -e

echo "🚀 بدء عملية نشر Harmoniya على Vercel..."

# التحقق من تثبيت Vercel CLI
if ! command -v vercel &> /dev/null; then
    echo "📦 تثبيت Vercel CLI..."
    npm install -g vercel
fi

# الدخول إلى مجلد الواجهة الأمامية
cd frontend

echo "🔧 إعداد متغيرات البيئة..."
# إعداد متغيرات البيئة للإنتاج
export NEXT_PUBLIC_API_URL="https://harmoniya-backend.onrender.com/api/v1"
export NEXT_PUBLIC_WS_URL="wss://harmoniya-backend.onrender.com/ws"
export NEXT_PUBLIC_APP_NAME="Harmoniya"
export NEXT_PUBLIC_APP_VERSION="1.0.0"

echo "🏗️ بناء المشروع..."
npm run build

echo "📤 نشر على Vercel..."
vercel --prod

echo "✅ تم النشر بنجاح!"
echo ""
echo "🌐 روابط المشروع:"
echo "- الواجهة الأمامية: https://harmoniya.vercel.app"
echo "- الواجهة الخلفية: https://harmoniya-backend.onrender.com"
echo "- وثائق API: https://harmoniya-backend.onrender.com/docs"
echo ""
echo "📧 لا تنسى تحديث متغيرات البيئة في لوحة تحكم Vercel:"
echo "- NEXT_PUBLIC_API_URL"
echo "- NEXT_PUBLIC_WS_URL"