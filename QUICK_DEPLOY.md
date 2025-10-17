# 🚀 نشر سريع - Harmoniya

## الخطوة 1: رفع المشروع على GitHub

```bash
# استبدل YOUR_USERNAME باسم المستخدم الخاص بك
git remote set-url origin https://github.com/YOUR_USERNAME/harmoniya-next.git
git push -u origin main
```

## الخطوة 2: نشر الواجهة الأمامية على Vercel

```bash
# تثبيت Vercel CLI
npm install -g vercel

# النشر
cd frontend
vercel --prod
```

## الخطوة 3: نشر الواجهة الخلفية على Render

1. اذهب إلى [render.com](https://render.com)
2. ربط مستودع GitHub
3. إنشاء Web Service جديد
4. إعدادات:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
   - **Runtime**: `Python 3`

## الخطوة 4: إعدادات البيئة

### في Vercel:
```
NEXT_PUBLIC_API_URL=https://your-app-name.onrender.com/api/v1
NEXT_PUBLIC_WS_URL=wss://your-app-name.onrender.com/ws
```

### في Render:
```
DATABASE_URL=sqlite:///./harmoniya.db
OPENAI_API_KEY=your_openai_key_here
```

## ✅ تم!

الروابط النهائية:
- **الواجهة الأمامية**: https://your-app.vercel.app
- **الواجهة الخلفية**: https://your-app.onrender.com
- **وثائق API**: https://your-app.onrender.com/docs

---

**ملاحظة**: استبدل `your-app-name` باسم التطبيق الخاص بك.