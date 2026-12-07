# استاندارد CI/CD — افزوده 1.1.0-rc.1

هدف: کم کردن اجرای تکراری، خطاهای زیرساختی و خواندن لاگ بی‌دلیل، بدون حذف آزمون‌های واقعی یا گیت پذیرش. این سند مکمل ۴۸ بند نسخه اول است؛ بندهای 49–60 در STANDARD الزام عمومی‌اند. قبل از تغییر، CI_POLICY را با معماری واقعی تکمیل کن.

| گیت | زمان اجرا | کنترل |
|---|---|---|
| FAST | تغییر کوچک مرتبط، محلی یا push توسعه | syntax/type/lint و تست سریع مرتبط؛ تعداد تست صفر قبول نیست |
| MODULE | تغییر رفتار یا وابستگی | آزمون هدفمند، قرارداد و داده مصنوعی |
| INTEGRATION | پایان موج؛ بلافاصله برای schema/shared/security/مالی/علمی | SQL/service/contract و regression لازم؛ نه build بی‌دلیل هر push |
| PACKAGE | نقطه عطف یا تغییر مؤثر بر نصب/بسته | بسته واقعی، هش، install/start/readback |
| FINAL | پیش از انتشار با مجوز | مجموعه کامل، محیط مقصد، پذیرش مستقل، شواهد |

## پیش از اجرای سنگین
پلتفرم runner، toolchain، service health، image/dependency pin، دسترسی به ورودی و مسیر scratch را بررسی کن. برای container از manifest/index digest درست و platform معین استفاده کن؛ config ID برابر manifest نیست. اگر فقط tag نسخه‌دار و config pin معتبر داری، ابتدا config/platform را احراز و RepoDigest صحیح را ثبت کن، سپس همان artifact محلی یا manifest احرازشده را بدون pull مجدد اجرا کن. تغییر pin نیاز به review دارد؛ هیچ fallback آزاد یا ادعای موفقیت پیش‌بررسی ناکام.

## انتخاب trigger و لغو
dependency متعدی و required checks را بررسی کن؛ doc-only و path نامرتبط می‌توانند از آزمون اختیاری سنگین معاف شوند، اما required check به علت path filter ممکن است pending بماند. برای گیت لازم مسیر تصمیم قابل ممیزی و نتیجه مشخص داشته باش؛ skip را pass ننام. نمونه‌ها را بدون تطبیق فعال نکن. فقط workflow/ref یکسان و push اتوماتیک توسعه/بازبینی که اجرای جدید جایگزین تمام پوشش قبلی است قابل لغو است. workflow_dispatch، release، migration، deployment، پذیرش و capture evidence با run_id مستقل و بدون لغو خودکار.

## شکست و Retry
از latest run روی SHA/ref واقعی، نخستین step شکست‌خورده و شاهد کوتاه شروع کن. زیرساخت گذرا (اختلال موقت اثبات‌شده)، زیرساخت قطعی (ایمیج موجود نیست/تنظیم runner)، provenance، fixture/setup، assertion واقعی، security/authorization و unknown جدا باشند. دسته را با شاهد واقعی مشخص کن. ابزار ci_triage.py فقط رسید مرورشده را اعتبارسنجی می‌کند؛ خودش علت را از لاگ حدس نمی‌زند. حداکثر یک retry هدفمند job فقط برای اختلال گذرای تأییدشده، همان SHA، ایمن و با بازبینی؛ run_attempt > 1 یا failure ناشناخته ⇒ توقف retry و بررسی. پس از تغییر code/config، run جدید با SHA جدید؛ rerun همان اجرای قدیمی اثبات اصلاح نیست. وضعیت skip/cancel/neutral/blocked/timeout ناموفق در پذیرش است؛ success فقط پس از بررسی پوشش واقعی می‌تواند شاهد همان محدوده باشد.

## شواهد و منابع
CI_FAILURE_REPORT، receipt schema و ابزار محلی؛ گزارش سنجش قبل/بعد در ci-metrics.csv. اندازه‌گیری تعداد workflow، failure و cancellation، attempt و job minutes/زمان اجرا به تفکیک HEAD/branch/workflow/trigger؛ توکن و هزینه واقعی جدا و unknown اگر قابل دسترس نیستند. اطلاعات خصوصی یا transcript کامل در prompt/Git ثبت نشود. سوابق قبلی و هشدارها حذف نشوند. قواعد حوزه حساس و review/approval پابرجا هستند. هیچ ادغام/انتشار خودکار. [منابع رسمی](SOURCES.md).
