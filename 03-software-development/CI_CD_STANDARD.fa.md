<div dir="rtl" lang="fa" align="right">

# استاندارد CI/CD — افزوده 1.1.0-rc.1


هدف: کم کردن اجرای تکراری، خطاهای زیرساختی و خواندن لاگ بی‌دلیل، بدون حذف آزمون‌های واقعی یا گیت پذیرش. این سند مکمل ۴۸ بند نسخه اول است؛ بندهای <span dir="ltr">49–60</span> در STANDARD الزام عمومی‌اند. قبل از تغییر، <span dir="ltr">CI_POLICY</span> را با معماری واقعی تکمیل کن.

| گیت | زمان اجرا | کنترل |
|---|---|---|
| FAST | تغییر کوچک مرتبط، محلی یا push توسعه | <span dir="ltr">syntax/type/lint</span> و تست سریع مرتبط؛ تعداد تست صفر قبول نیست |
| MODULE | تغییر رفتار یا وابستگی | آزمون هدفمند، قرارداد و داده مصنوعی |
| INTEGRATION | پایان موج؛ بلافاصله برای <span dir="ltr">schema/shared/security/</span>مالی/علمی | <span dir="ltr">SQL/service/contract</span> و regression لازم؛ نه build بی‌دلیل هر push |
| PACKAGE | نقطهٔ عطف یا تغییر مؤثر بر نصب/بسته | بسته واقعی، هش، <span dir="ltr">install/start/readback</span> |
| FINAL | پیش از انتشار با مجوز | مجموعه کامل، محیط مقصد، پذیرش مستقل، شواهد |


## پیش از اجرای سنگین

پلتفرم runner، toolchain، <span dir="ltr">service health</span>، <span dir="ltr">image/dependency pin</span>، دسترسی به ورودی و مسیر scratch را بررسی کن. برای container از <span dir="ltr">manifest/index digest</span> درست و platform معین استفاده کن؛ <span dir="ltr">config ID</span> برابر manifest نیست. اگر فقط tag نسخه‌دار و <span dir="ltr">config pin</span> معتبر داری، ابتدا <span dir="ltr">config/platform</span> را احراز و RepoDigest صحیح را ثبت کن، سپس همان artifact محلی یا manifest احرازشده را بدون pull مجدد اجرا کن. تغییر pin نیاز به review دارد؛ هیچ fallback آزاد یا ادعای موفقیت پیش‌بررسی ناکام.

## انتخاب trigger و لغو

dependency متعدی و <span dir="ltr">required checks</span> را بررسی کن؛ <span dir="ltr">doc-only</span> و path نامرتبط می‌توانند از آزمون اختیاری سنگین معاف شوند، اما <span dir="ltr">required check</span> به علت <span dir="ltr">path filter</span> ممکن است pending بماند. برای گیت لازم مسیر تصمیم قابل ممیزی و نتیجه مشخص داشته باش؛ skip را pass ننام. نمونه‌ها را بدون تطبیق فعال نکن. فقط <span dir="ltr">workflow/ref</span> یکسان و push اتوماتیک توسعه/بازبینی که اجرای جدید جایگزین تمام پوشش قبلی است قابل لغو است. <span dir="ltr">workflow_dispatch</span>، release، migration، deployment، پذیرش و <span dir="ltr">capture evidence</span> با <span dir="ltr">run_id</span> مستقل و بدون لغو خودکار.

## شکست و Retry

از <span dir="ltr">latest run</span> روی <span dir="ltr">SHA/ref</span> واقعی، نخستین step شکست‌خورده و شاهد کوتاه شروع کن. زیرساخت گذرا (اختلال موقت اثبات‌شده)، زیرساخت قطعی (ایمیج موجود نیست/تنظیم runner)، provenance، <span dir="ltr">fixture/setup</span>، assertion واقعی، <span dir="ltr">security/authorization</span> و unknown جدا باشند. دسته را با شاهد واقعی مشخص کن. ابزار <span dir="ltr">ci_triage.py</span> فقط رسید مرورشده را اعتبارسنجی می‌کند؛ خودش علت را از لاگ حدس نمی‌زند. حداکثر یک retry هدفمند job فقط برای اختلال گذرای تأییدشده، همان SHA، ایمن و با بازبینی؛ <span dir="ltr">run_attempt</span> > 1 یا failure ناشناخته ⇒ توقف retry و بررسی. پس از تغییر <span dir="ltr">code/config</span>، run جدید با SHA جدید؛ rerun همان اجرای قدیمی اثبات اصلاح نیست. وضعیت <span dir="ltr">skip/cancel/neutral/blocked/timeout</span> ناموفق در پذیرش است؛ success فقط پس از بررسی پوشش واقعی می‌تواند شاهد همان محدوده باشد.

## شواهد و منابع

<span dir="ltr">CI_FAILURE_REPORT</span>، <span dir="ltr">receipt schema</span> و ابزار محلی؛ گزارش سنجش قبل/بعد در <span dir="ltr">ci-metrics.csv</span>. اندازه‌گیری تعداد workflow، failure و cancellation، attempt و <span dir="ltr">job minutes/</span>زمان اجرا به تفکیک <span dir="ltr">HEAD/branch/workflow/trigger</span>؛ توکن و هزینه واقعی جدا و unknown اگر قابل دسترس نیستند. اطلاعات خصوصی یا transcript کامل در <span dir="ltr">prompt/Git</span> ثبت نشود. سوابق قبلی و هشدارها حذف نشوند. قواعد حوزه حساس و <span dir="ltr">review/approval</span> پابرجا هستند. هیچ ادغام/انتشار خودکار. [منابع رسمی](SOURCES.md).

</div>
