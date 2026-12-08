<div dir="rtl" lang="fa" align="right">

# شواهد نسخه 1.0.0

طبق یادداشت‌های اعتبارسنجی نسخه پیشین (نتایج تاریخی، نه اجرای تازه در این snapshot)، محیط آزمون ابزارها: Linux، <span dir="ltr">Python 3.13.5</span>، فرمان <span dir="ltr">python -B -m unittest discover -s tests -v</span> در پوشه موقت مستقل. ۱۶ آزمون، ۱۶ موفق، بدون skip در این محیط (۹٫۴۸۳ ثانیه). داده‌ها صرفاً fixture ساختگی بودند.
- حفظ <span dir="ltr">artifact/</span>لاگ، پاک‌سازی run موفق، شکست و <span dir="ltr">exit code</span>، retain، inventory فقط خواندنی، مسیر نامرتبط، marker تغییرکرده، symlink، همپوشانی، artifact مفقود، توقف گیت، <span dir="ltr">config review</span>، <span dir="ltr">hook JSON</span> و bootstrap بدون overwrite.
- لغو و خطای قفل با mock آزموده شدند؛ <span dir="ltr">hard kill</span>، <span dir="ltr">process-tree</span> مستقل ویندوز، <span dir="ltr">NTFS/exFAT</span>، junction واقعی و قفل واقعی هنوز آزموده نشده‌اند.
- شش فایل Python آزموده‌شده با <span dir="ltr">Git blob SHA-256</span> تطبیق داده شدند. این آزمون، صحت پروژه‌های پذیرنده یا صرفه‌جویی واقعی توکن را تأیید نمی‌کند.
- CI، hook و config نمونه غیرفعال‌اند. قبل از استفاده در Windows و هر محصول، adapter و گیت واقعی را روی fixture بسنج و قواعد اصلی پروژه را حفظ کن.

## شواهد تکمیلی 1.1.0-rc.1 — 2026-12-07

- فقط ۸ آزمون تازه <span dir="ltr">test_ci_triage.py</span> در پوشه مستقل Linux با Python و fixture ساختگی اجرا شدند؛ هر ۸ موفق (۰٫۰۰۵ ثانیه).
- تشخیص SHA قدیمی، دسته‌بندی خطا از شاهد ثبت‌شده، Retry یک‌باره مشروط، رد داده ناسازگار، وضعیت <span dir="ltr">cancel/skip/timeout</span>، عدم ادعای پذیرش و محدودیت ورودی/عدم بازتاب شاهد خام آزموده شدند.
- ۱۶ نتیجه نسخه <span dir="ltr">1.0.0</span> شاهد تاریخی است؛ اجرای کامل ۲۴ تست با هم، Windows و workflowهای جدید در runner هنوز انجام نشده‌اند. نمونه‌ها inactive هستند. هیچ اندازه‌گیری صرفه‌جویی واقعی ادعا نشده.

## اعتبارسنجی اسکیل تکمیلی pori-adaptive-memory v1.0 — 2026-12-07


- اجرای مستقل <span dir="ltr">`python -B -m unittest discover -s .agents/skills/pori-adaptive-memory/tests -v`</span> روی <span dir="ltr">Linux/Python 3.13.5</span> با داده‌های ساختگی: ۲۲ آزمون موفق، بدون skip. این نتیجه در یادداشت نسخه پیشین ثبت شده است.
- آزمون‌ها: گزینش دقیق مسیر و موضوع، عدم بازکردن یادداشت نامرتبط، محدودیت خروجی و تعداد، جداسازی پروژه، جلوگیری از یادگیری بی‌ارزش/تکراری، حفظ شناسهٔ علت و دامنه پس از Distillation، رد ادغام قاعده محافظت‌شده و فایل نامعتبر/پیوند.
- این آزمون، رفتار واقعی عامل Codex، هم‌ارزی معنایی اصول، وجود <span dir="ltr">Git ref</span> پیشنهادی در پروژه مقصد یا میزان صرفه‌جویی واقعی توکن را تأیید نمی‌کند. ارزیابی اختیاری مقایسه‌ای در <span dir="ltr">`references/eval.md`</span> اسکیل؛ اجرای Windows و پذیرش پروژه مقصد هنوز انجام نشده است. ۶۰ بند پایه تغییر نکرده‌اند.

## نسخه انتشار با فضای نام Pori

نتایج بالا شواهد تاریخی ثبت‌شده‌اند. پس از تغییر نام فضای داخلی ابزارها، اسکیل‌ها و عمومی‌سازی نمونه‌ها، آزمون‌ها در این snapshot دوباره اجرا نشده‌اند. برای پذیرش، آزمون‌های ابزار و اسکیل و گیت‌های واقعی محیط مقصد را اجرا و نتایج تازه ثبت کنید.

## اطلاعات تماس

افزودن اطلاعات تماس فقط در مستندات، NOTICE و متن راهنمای CLI انجام شده است؛ این تغییر شامل ارتباط شبکه‌ای یا تغییر در منطق اصلی ابزارها نیست. آزمون اجرایی تازه برای این تغییر در این مرحله ثبت نشده است.

## افزونهٔ سه ابزار محلی اختیاری v0.1 — 2026-12-07


- مبنای ادغام: snapshot عمومی <span dir="ltr">`3ec6e8d30287ca85eff2a36f85193fef3bf45c00e908b8fb0840cdab042a4bfd`</span>؛ بستهٔ بازبینی مستقل با <span dir="ltr">SHA-256</span> <span dir="ltr">`61e03611f9cc1854c59cebb87f9c26cf0b1a9c3e22bd9ba31f89c451b3b92516`</span>. تمام checksumهای بسته بررسی شدند. چهار فایل اجرایی و یک فایل آزمون دقیقاً با <span dir="ltr">Git blob</span>های فایل‌های آزموده‌شده تطبیق داده شدند. فقط وضعیت راهنما و ارجاع‌های مستندات برای ادغام به‌روز شده‌اند.
- اجرای تازه و مستقل پیش از ادغام: Linux / <span dir="ltr">Python 3.13.5</span>، fixture ساختگی، <span dir="ltr">`python -B -m unittest discover -s 03-software-development/tests -p test_pori_optional_local.py -v`</span>؛ **20 اجرا، 20 موفق، 0 شکست، 0 skip، 7.717 ثانیه**. این نتیجه فقط suite جدید را پوشش می‌دهد، نه اجرای کامل آزمون‌های قبلی.
- شواهد: audit منع <span dir="ltr">socket/process</span>، کنترل ایستای imports و callsite، تطبیق <span dir="ltr">SHA-256</span> و <span dir="ltr">exit code</span>، عدم تغییر فایل اصلی، سقف خروجی <span dir="ltr">JSON 4096</span> بایت، scope و مجوز صریح ایندکس، رد داده/مسیر/پیوند نامعتبر، به‌روزرسانی افزایشی و تشخیص داده قدیمی، و Doctor فقط مشاهده‌ای.
- bootstrap فعلی با بررسی سورس، فایل‌های جدید tools، tests و templates را صرفاً <span dir="ltr">copy-missing-only</span> منتقل می‌کند؛ گیت‌ها و اسکیل‌های موجود تغییر نکرده‌اند. هیچ <span dir="ltr">workflow/Hook/config</span> فعال، وابستگی خارجی یا فراخوانی اجباری اضافه نشده است.
- محدودیت: <span dir="ltr">Windows 10</span>، <span dir="ltr">NTFS/exFAT</span>، نصب/اجرای واقعی در Codex، اجرای کامل suite قبلی و ایزوله‌سازی شبکه سطح سیستم‌عامل در این مرحله آزموده نشده‌اند. <span dir="ltr">audit Python</span> دفاع تکمیلی است، نه sandbox؛ درایو شبکه‌ای mount‌شده یا محیط آلوده خارج از تضمین است. هیچ کاهش قطعی توکن یا پذیرش محصول ادعا نشده. انتشار کد اختیاری، فعال‌سازی در پروژه مقصد محسوب نمی‌شود. قبل از استفاده، راهنمای <span dir="ltr">`templates/PORI_LOCAL_TOOLS.md`</span> و آزمون محیط مقصد را بررسی کنید.

## ادغام افزونهٔ اختیاری Efficiency Preview v0.2 — 2026-12-07


- ۱۱ فایل افزایشی بستهٔ <span dir="ltr">v0.2</span> با <span dir="ltr">SHA-256</span> و <span dir="ltr">Git blob SHA-256</span> بررسی شدند؛ مبنا <span dir="ltr">`ae3a684e630d5a4f3366a4b72e6d80846129d60ed02bb73426579b5482e5f47d`</span> است. در بازبینی ادغام، ۲۸ آزمون جدید با فایل‌های پایهٔ <span dir="ltr">`pori_local.py`</span> و <span dir="ltr">`pori_index.py`</span> دارای هش منطبق با GitHub، روی fixture مستقل Linux در <span dir="ltr">6.405</span> ثانیه موفق شدند (بدون skip). این آزمون Checkout کامل یا suite قبلی نبود.
- راهنما: <span dir="ltr">[PORI_EFFICIENCY_PREVIEW.fa.md](templates/PORI_EFFICIENCY_PREVIEW.fa.md)</span>؛ [شواهد و محدودیت‌ها](VALIDATION_EFFICIENCY_PREVIEW.md). قابلیت‌ها Preview و <span dir="ltr">opt-in</span> هستند، هیچ <span dir="ltr">Hook/CI/config</span> فعال نشده و هیچ نتیجهٔ تست قدیمی برای تغییر جدید پذیرفته نمی‌شود. آزمون کامل <span dir="ltr">Windows 10</span>، suite قبلی و بنچمارک واقعی توکن Codex همچنان لازم‌اند؛ ادغام سورس به معنای پذیرش محیط مقصد یا اثبات کاهش توکن نیست.

</div>
