# دليل النشر - Harmoniya

## 🚀 النشر على Vercel (موصى به)

### المتطلبات
- حساب على Vercel
- حساب على GitHub
- Node.js 18+

### الخطوات

#### 1. ربط المشروع بـ GitHub
```bash
# استبدل YOUR_USERNAME باسم المستخدم الخاص بك
git remote set-url origin https://github.com/YOUR_USERNAME/harmoniya-next.git
git push -u origin main
```

#### 2. النشر على Vercel
```bash
# الطريقة الأولى: استخدام السكربت الجاهز
./deploy-vercel.sh

# الطريقة الثانية: يدوياً
cd frontend
npm install -g vercel
vercel --prod
```

#### 3. إعدادات Vercel
في لوحة تحكم Vercel، أضف متغيرات البيئة التالية:
```
NEXT_PUBLIC_API_URL=https://harmoniya-backend.onrender.com/api/v1
NEXT_PUBLIC_WS_URL=wss://harmoniya-backend.onrender.com/ws
NEXT_PUBLIC_APP_NAME=Harmoniya
NEXT_PUBLIC_APP_VERSION=1.0.0
```

## 🐳 النشر باستخدام Docker

### بناء الحاويات
```bash
docker-compose up -d --build
```

### الوصول إلى التطبيق
- الواجهة الأمامية: http://localhost:3000
- الواجهة الخلفية: http://localhost:8001
- وثائق API: http://localhost:8001/docs

## ☁️ النشر على Render

### الواجهة الخلفية
1. اربط مستودع GitHub بـ Render
2. اختر `Web Service`
3. اضبط الإعدادات:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
   - Environment: `Python 3`

### الواجهة الأمامية
1. اختر `Static Site`
2. اضبط الإعدادات:
   - Build Command: `npm run build`
   - Publish Directory: `frontend/.next`
   - Environment Variables: نفس متغيرات Vercel

## 🔧 متغيرات البيئة

### التطوير (`.env.local`)
```env
NEXT_PUBLIC_API_URL=http://localhost:8001/api/v1
NEXT_PUBLIC_WS_URL=ws://localhost:8001/ws
DATABASE_URL=sqlite:///./harmoniya.db
OPENAI_API_KEY=your_openai_api_key_here
```

### الإنتاج (`.env.production`)
```env
NEXT_PUBLIC_API_URL=https://harmoniya-backend.onrender.com/api/v1
NEXT_PUBLIC_WS_URL=wss://harmoniya-backend.onrender.com/ws
DATABASE_URL=postgresql://user:password@host:5432/harmoniya_prod
OPENAI_API_KEY=your_production_openai_api_key
SECRET_KEY=your_production_secret_key
```

## 📊 المراقبة والتسجيل

### السجلات
- الواجهة الخلفية: `logs/app.log`
- الواجهة الأمامية: Vercel Logs
- Docker: `docker-compose logs -f`

### المراقبة
- صحة API: `/api/v1/health`
- مقاييس الأداء: `/api/v1/metrics`

## 🔄 CI/CD

### GitHub Actions
يتم تشغيل CI/CD تلقائياً عند:
- Push إلى main branch
- إنشاء Pull Request
- الإصدارات الجديدة

### خطوات CI/CD
1. فحص الكود (Linting)
2. بناء المشروع
3. تشغيل الاختبارات
4. بناء Docker images
5. النشر على البيئة المستهدفة

## 🛠️ استكشاف الأخطاء

### مشاكل شائعة

#### 1. فشل بناء الواجهة الأمامية
```bash
# مسح ذاكرة التخزين المؤقت
rm -rf frontend/.next
npm install
npm run build
```

#### 2. مشاكل في الاتصال بالواجهة الخلفية
- تحقق من متغيرات البيئة
- تأكد من تشغيل الواجهة الخلفية
- تحقق من إعدادات CORS

#### 3. مشاكل في Docker
```bash
# إعادة بناء الحاويات
docker-compose down
docker-compose up -d --build
```

## 📞 الدعم

- 📧 البريد: support@harmoniya.com
- 📖 الوثائق: https://docs.harmoniya.com
- 🐛 الإبلاغ عن الأخطاء: https://github.com/YOUR_USERNAME/harmoniya-next/issues

---

**ملاحظة**: تأكد من تحديث `YOUR_USERNAME` في جميع الروابط باسم المستخدم الخاص بك على GitHub.