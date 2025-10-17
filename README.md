# Harmoniya - تطبيق دعم الحمل الشامل

تطبيق ويب متقدم لدعم الحوامل مع تصوير ثلاثي الأبعاد للجنين وتتبع المزاج واستشارات طبية ذكية.

## 🌟 المميزات الرئيسية

### 🤱 رعاية الحمل
- **تصوير ثلاثي الأبعاد للجنين**: عرض تفاعلي لتطور الجنين أسبوعياً
- **تتبع نمو الجنين**: معلومات مفصلة عن كل مرحلة من مراحل الحمل
- **مؤشرات صحة الأم**: تتبع الوزن، ضغط الدم، ومستوى السكر

### 🧠 التحليل الذكي
- **تحليل المزاج**: تتبع الحالة النفسية وتقديم توصيات مخصصة
- **استشارات طبية**: ردود ذكية مبنية على مصادر طبية موثوقة
- **توصيات مخصصة**: مقترحات للتمارين والغذاء والراحة

### 💬 التواصل الأسري
- **دردشة جماعية**: تواصل مع الزوج والأقارب
- **مشاركة الصور**: رفع ومشاركة صور البطن المتنامي
- **جدولة المواعيد**: تذكيرات بالزيارات الطبية

### 📊 التقارير والتحليلات
- **تقارير صحية شاملة**: تحليل البيانات الصحية
- **رسوم بيانية تفاعلية**: عرض التطورات الزمنية
- **تصدير البيانات**: إمكانية مشاركة التقارير مع الأطباء

## 🏗️ بنية المشروع

```
harmoniya-next/
├── backend/                 # الواجهة الخلفية (FastAPI)
│   ├── app/
│   │   ├── api/            # نقاط النهاية API
│   │   ├── core/           # الإعدادات الأساسية
│   │   ├── models/         # نماذج البيانات
│   │   ├── services/       # الخدمات المنطقية
│   │   └── utils/          # الأدوات المساعدة
│   ├── crawler/            # زاحف الويب للمصادر الطبية
│   ├── knowledge_store/    # قاعدة المعرفة
│   └── ml_training/        # تدريب النماذج الذكية
├── frontend/               # الواجهة الأمامية (Next.js)
│   ├── pages/              # الصفحات
│   ├── components/         # المكونات
│   ├── services/           # الخدمات
│   └── styles/             # الأنماط
├── admin/                  # لوحة التحكم
├── infrastructure/         # البنية التحتية
└── docs/                   # الوثائق
```

## 🚀 التثبيت والتشغيل

### المتطلبات الأساسية
- Node.js 18+
- Python 3.11+
- Git

### تشغيل محلي

1. **نسخ المشروع**
```bash
git clone https://github.com/your-username/harmoniya-next.git
cd harmoniya-next
```

2. **إعداد الواجهة الخلفية**
```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # على Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8001
```

3. **إعداد الواجهة الأمامية**
```bash
cd frontend
npm install
npm run dev
```

4. **الوصول إلى التطبيق**
- الواجهة الأمامية: http://localhost:3000
- الواجهة الخلفية: http://localhost:8001
- وثائق API: http://localhost:8001/docs

## 🌐 النشر

### Vercel (موصى به للواجهة الأمامية)

1. **تثبيت Vercel CLI**
```bash
npm i -g vercel
```

2. **نشر الواجهة الأمامية**
```bash
cd frontend
vercel --prod
```

### Render (موصى به للواجهة الخلفية)

1. **إنشاء حساب على Render**
2. **ربط المستودع على GitHub**
3. **إعداد متغيرات البيئة**
4. **النشر التلقائي**

### Docker (للنشر الكامل)

```bash
# بناء وتشغيل الحاويات
docker-compose up -d

# عرض السجلات
docker-compose logs -f
```

## 🔧 الإعدادات

### متغيرات البيئة

انسخ `.env.example` إلى `.env.local` وقم بتحديث القيم:

```env
# الواجهة الأمامية
NEXT_PUBLIC_API_URL=http://localhost:8001/api/v1
NEXT_PUBLIC_WS_URL=ws://localhost:8001/ws

# الواجهة الخلفية
DATABASE_URL=sqlite:///./harmoniya.db
OPENAI_API_KEY=your_openai_api_key
```

## 📱 التقنيات المستخدمة

### الواجهة الأمامية
- **Next.js 13**: إطار العمل React
- **Three.js**: الرسوميات ثلاثية الأبعاد
- **TensorFlow.js**: التعلم الآلي في المتصفح
- **Socket.io**: الاتصال الفوري
- **Styled Components**: الأنماط

### الواجهة الخلفية
- **FastAPI**: إطار العمل Python
- **SQLAlchemy**: ORM لقاعدة البيانات
- **FAISS**: البحث الدلالي
- **BeautifulSoup**: تحليل HTML
- **Scikit-learn**: التعلم الآلي

### البنية التحتية
- **Docker**: حاويات التطبيقات
- **GitHub Actions**: CI/CD
- **Vercel**: استضافة الواجهة الأمامية
- **Render**: استضافة الواجهة الخلفية

## 🤝 المساهمة

نرحب بالمساهمات! يرجى اتباع الخطوات التالية:

1. Fork المشروع
2. إنشاء فرع جديد (`git checkout -b feature/AmazingFeature`)
3. عمل Commit (`git commit -m 'Add some AmazingFeature'`)
4. الدفع إلى الفرع (`git push origin feature/AmazingFeature`)
5. إنشاء Pull Request

## 📄 الترخيص

هذا المشروع مرخص تحت ترخيص MIT - انظر ملف [LICENSE](LICENSE) للتفاصيل.

## 🆘 الدعم

- 📧 البريد الإلكتروني: support@harmoniya.com
- 💬 الدردشة: https://discord.gg/harmoniya
- 📖 الوثائق: https://docs.harmoniya.com

## 🙏 الشكر والتقدير

- الأطباء والمستشارين الطبيين الذين ساهموا بالمحتوى
- مجتمع المصادر المفتوحة
- المستخدمين الأوائل الذين قدموا ملاحظات قيمة

---

**Harmoniya** - رحلة أمومة آمنة ومطمئنة 🤱✨