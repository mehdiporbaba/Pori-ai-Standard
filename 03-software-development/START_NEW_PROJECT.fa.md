<div dir="rtl" lang="fa" align="right">

# دستور شروع پروژه تازه (فقط یک بار به عامل بده)


از Pori AI Standard نسخه 1.1.0-rc.1 بخش 03 استفاده کن. هدف و دامنه محصول را از مالک دریافت یا از brief تأییدشده استخراج کن. پیش از کد، مسیر Git خصوصی، ریسک، stack و سازگاری محیط را احراز کن. در فایل PROJECT_BRIEF، ARCHITECTURE، DECISIONS، SECURITY و ROADMAP فرض‌ها و معیار پذیرش را ثبت کن؛ طرح داده، migration، dependency، قرارداد API، RTL/دسترسی‌پذیری و مجوز داده را متناسب با نیاز طراحی کن.

از ابزار bootstrap.py ابتدا dry-run و بعد copy-missing-only استفاده کن؛ نمونه‌های AGENTS و gitignore را به‌صورت دستی تطبیق بده. CURRENT_STATE و TEST_GATES را با فرمان‌های واقعی پروژه پر کن؛ اسکیل‌ها و ابزارهای wrapper را روی fixture بسنج. مسیر scratch و evidence را قبل از اولین Build تعیین کن. Config/Hook/CI و پروفایل نمونه را فقط پس از بازبینی و مجوز فعال کن.

پس از نخستین vertical slice، FAST و MODULE، سپس INTEGRATION؛ PACKAGE و FINAL تنها در نقاط عطف و اثر بسته‌بندی. تست‌ها از اولین تغییر کنار source باشند؛ در حوزه حساس شاهد مستقل و پذیرش مسئول لازم است. در هر task RUN_STATE و رسید پایان ثبت شود؛ هیچ دستور مخرب، انتشار، نصب سرویس خارجی یا استفاده از داده واقعی بدون مجوز. با گیت‌های واقعی و roadmap تأییدشده پیش برو و توقف غیرضروری نکن. جزئیات در STANDARD.fa.md.

پیش از فعال‌سازی CI، CI_POLICY و CI_CD_STANDARD را تکمیل و dependency/path/required-check واقعی را احراز کن؛ ابزار ci_triage و نمونه‌های غیرفعال فقط پس از تطبیق.

</div>
