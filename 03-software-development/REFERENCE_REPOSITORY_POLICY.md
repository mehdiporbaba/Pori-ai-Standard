# Reference repository policy — on demand


The shorter root AGENTS routes to this document; the following previous rules remain applicable. Read the relevant part before CI, adoption, changes affecting safety, release or public distribution. Do not copy this policy into each prompt.

<div dir="rtl" lang="fa" align="right">

- فقط بخش مرتبط از `03-software-development/` را بخوان؛ این مخزن فقط محتوای مستقل و قابل انتشار استاندارد توسعه را نگه می‌دارد.
- برای استاندارد توسعه، README، STANDARD و فایل مرتبط را بخوان؛ تست ابزارها: python -B -m unittest discover -s 03-software-development/tests -v. شواهد Windows جداگانه لازم‌اند.
- هیچ مخزن یا دارایی خصوصی عمومی نشود؛ راز، داده واقعی، log و scratch ثبت نشوند. الگوهای config/Hook/CI غیرفعال؛ تغییر و trust فقط با مجوز.
- استاندارد جدید را نسخه‌دار و قابل آزمون نگه دار؛ ادعای نتیجه یا صرفه‌جویی بدون شاهد ممنوع. در انتقال به پروژه‌ها فایل موجود را overwrite نکن.
- برای تغییر CI فقط بخش G استاندارد، CI_POLICY و اسکیل pori-ci-triage مرتبط را بخوان. از HEAD و job واقعی شروع کن؛ Retry قطعی و لغو اجرای پذیرش ممنوع؛ هیچ workflow نمونه را بدون مجوز فعال نکن.
- پیش از هر انتشار عمومی، فایل‌ها و تاریخچه Git، شاخه‌ها، PRها و متادیتای مؤلف را از نظر اسرار، اطلاعات شخصی و دارایی‌های خارج از دامنه بررسی کن. فقط نام و پیوند عمومیِ مجاز برای انتساب، و نمونه‌های ساختگی پذیرفته شوند. نتایج بررسی محدود به دامنه و روش واقعی آن است.
- در بازتوزیع یا پذیرش استاندارد، LICENSE و NOTICE و اعلامیه‌های لازم را طبق Apache-2.0 حفظ کن. مجوز فقط به محتوای مشمول دامنه مشخص‌شده در NOTICE تعلق دارد.

</div>
