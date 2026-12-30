# تشغيل NOVIX على GitHub

## ما الذي يحدث تلقائياً؟
عند كل Push إلى `main` أو `master`، وعند فتح Pull Request، يشغّل GitHub ملف `.github/workflows/ci.yml`:

1. يثبت Python 3.12 وحزم FastAPI، ثم يفحص صياغة ملفات Python ويشغّل اختبارات API.
2. يجهّز Java 17 وGradle 8.9 ويبني نسخة Android Debug.
3. يحفظ ملف `app-debug.apk` كـ Artifact باسم `NOVIX-debug-apk` لمدة 30 يوماً.

## تنزيل APK وتثبيته
1. افتح تبويب **Actions** في مستودع GitHub.
2. افتح أحدث تشغيل ناجح باسم **NOVIX CI — Android + Backend**.
3. من أسفل صفحة التشغيل، نزّل **NOVIX-debug-apk** وفك ضغطه.
4. انقل `app-debug.apk` إلى هاتف Android وافتحه، واسمح بالتثبيت من هذا المصدر إذا طلب Android ذلك.

هذه نسخة Debug للاختبار وليست إصدار متجر Google Play موقّعاً.

## تشغيل Backend
من مجلد `backend` انسخ `.env.example` إلى `.env`، وضع `JWT_SECRET` عشوائياً قوياً، ثم ثبّت `requirements.txt` وشغّل:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

افتح `/health` لفحص الخدمة و`/docs` لتجربة API. لا ترفع ملف `.env` أو كلمات المرور أو مفاتيح الإنتاج إلى GitHub.

## ملاحظة مهمة
نجاح الـ workflow يعني أن اختبارات الـ API نجحت وأن Android APK تم بناؤه. لا ينشر الـ workflow الـ Backend على استضافة عامة، ولا يثبت التطبيق على هاتف تلقائياً، ولا يحوّل النسخة الحالية إلى تطبيق Native Compose أو يفعّل ميزات تحتاج خدمات خارجية.
