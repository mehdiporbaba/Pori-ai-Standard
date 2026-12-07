# راهنمای ابزارهای استاندارد (Python 3.11+)

ابزارها وابستگی خارجی ندارند و برای پروژه‌های Windows/Linux طراحی شده‌اند؛ آزمون Windows واقعی قبل از استفاده الزامی است. فقط فرمان‌های بازبینی‌شده و همگام اجرا شوند. این ابزار sandbox یا process-tree manager نیست.

## نصب در پروژه مقصد
ابتدا کلون جداگانه خصوصی استاندارد و پروژه را آماده کن. از ریشه کلون استاندارد، در PowerShell یک خط:

    python -B .\03-software-development\tools\bootstrap.py --project "D:\MyProject"

پس از بازبینی فهرست، فقط فایل‌های مفقود را اضافه کن:

    python -B .\03-software-development\tools\bootstrap.py --project "D:\MyProject" --apply

AGENTS موجود را دستی merge کن. پیش از هر اجرای واقعی، محتوای .pori-standard/.gitignore.example را به .gitignore مقصد اضافه و عدم tracking خروجی را بررسی کن. اسکیل‌ها در .agents/skills و ابزارها در tools/pori-standard نصب می‌شوند. نمونه‌های .codex و CI غیرفعال باقی می‌مانند. bootstrap overwrite یا حذف ندارد؛ ارتقا نسخه باید با diff دستی صورت گیرد.

## اجرای نمونه بی‌خطر
از ریشه پروژه مقصد:

    python -B tools/pori-standard/pori_run.py run --joined -- python -B -c "print('synthetic smoke test')"

برای scratch اختصاصی D (نام پروژه و مسیر را عوض کن؛ باید درایو محلی سازگار، فضای کافی و ACL خصوصی داشته باشد):

    python -B tools/pori-standard/pori_run.py run --scratch-root "D:\DevScratch\Scratch\MyProject" --joined -- python -B -c "print('synthetic smoke test')"

ریشه بیرون پروژه باید تازه/خالی یا دارای marker همین پروژه باشد. مسیر پیش‌فرض .pori-local/scratch است؛ .pori-local/evidence شامل manifest.json، step-*.log و receipt.json است. TEMP/TMP/TMPDIR و PORI_SCRATCH/PORI_EVIDENCE فقط در محیط فرزند تنظیم می‌شوند. فرمان با argv و shell=False؛ روی Windows فایل cmd/bat رد می‌شود، از executable واقعی یا adapter بازبینی‌شده استفاده کن (برای npm، node.exe و مسیر دقیق npm-cli.js).

--joined یعنی adapter در تمام مسیرهای موفقیت منتظر فرزندان مانده و handleها را بسته است؛ روی Windows wrapper به‌تنهایی همه descendants یا detached process را اثبات نمی‌کند. اگر این قرارداد احراز نشده، پاک‌سازی را فعال نکن. --keep صریحاً کل scratch را حفظ می‌کند. --preserve path/to/result.zip فایل معمولی داخل scratch را با SHA-256 به evidence منتقل می‌کند؛ برای چند فایل گزینه تکرار شود. پوشه‌های artifact را adapter به مقصد evidence مجاز صادر کند. خروجی‌ ضروری یا log را در scratch تنها نگذار.

در موفقیت با قرارداد joined، marker و identity و درخت بدون لینک بررسی و فقط همان run حذف می‌شود. در شکست، لغو، فایل قفل‌شده یا ابهام scratch حفظ می‌شود و receipt دلیل/exit را دارد. hard kill، race خصمانه، ACL نامطمئن یا ابزارهایی که محیط Temp را نادیده می‌گیرند خارج تضمین‌اند. هیچ پاک‌سازی سراسری انجام نمی‌شود. گزارش cleanup ناقص را مخفی نکن. پیش از حذف باقی‌مانده قدیمی، مالکیت، توقف process و نیاز شواهد را دستی احراز کن.

## بررسی read-only اجراهای باقی‌مانده

    python -B tools/pori-standard/pori_run.py inventory --scratch-root "D:\DevScratch\Scratch\MyProject"

این فرمان هیچ فایل قدیمی را حذف نمی‌کند و marker به تنهایی اثبات عدم استفاده نیست.

## گیت‌ها
از نمونه .pori-standard/gates.json.example یا profiles استفاده کن. همه پنج gate را با argv واقعی پروژه تکمیل و review کن. joined برای هر gate تنها پس از آزمون واقعی true؛ reviewed=true بعد از بازبینی همه فرمان‌ها. config پروژه را با نام .pori-standard/gates.json نگه دار. سپس:

    python -B tools/pori-standard/pori_gate.py FAST --config .pori-standard/gates.json --approved

    python -B tools/pori-standard/pori_gate.py PACKAGE --config .pori-standard/gates.json --approved --milestone

فرمان‌ها در یک run به ترتیب اجرا و در اولین شکست متوقف می‌شوند. --approved اعلام بازبینی محدوده و فرمان است، نه مجوز محصول؛ PACKAGE/FINAL نیاز به --milestone دارند. runner هیچ تستی را از cache قبول نمی‌کند و نتیجه صفر جای پذیرش نیست.

## آزمون خود ابزار
از ریشه استاندارد: python -B -m unittest discover -s 03-software-development/tests -v
از ریشه پروژه مقصد: python -B -m unittest discover -s tools/pori-standard/tests -v
آزمون bootstrap در نسخه نصب‌شده که installer کپی نمی‌شود، skip موجه دارد. Windows، junction واقعی، فایل قفل‌شده واقعی و لغو واقعی فرآیند باید در محیط مقصد تکمیل شوند. برای PowerShell فرمان‌ها تک‌خطی باشند.

## تصمیم‌گیری آفلاین CI
ابتدا رسید کوتاه و پاک‌سازی‌شده را مطابق schemas/ci-receipt.schema.json و نمونه examples/ci/ci-receipt.json.example بساز. دسته شکست باید از شاهد واقعی تعیین شود، نه حدس مدل. در پروژه مقصد (پس از انتقال ابزار):
    python -B tools/pori-standard/ci_triage.py .pori-local/ci-receipt.json
خروجی action فقط توصیه است؛ exit صفر یعنی رسید قابل پردازش است نه CI سبز. ابزار شبکه، rerun، cancel، merge یا deploy ندارد و متن شاهد خام را چاپ نمی‌کند. سقف ورودی ۶۴ KiB و هر شرح خطا ۶۰۰ نویسه است. از CI_POLICY و CI_FAILURE_REPORT برای بازبینی انسانی استفاده کن.

## حفظ مجوز در پروژه مقصد

bootstrap با همان copy-missing-only، نسخه‌های `templates/LICENSE` و `templates/NOTICE` را در `.pori-standard/LICENSE` و `.pori-standard/NOTICE` پروژه مقصد کپی می‌کند. فایل مجوز پروژه مقصد بازنویسی نمی‌شود. اگر فایل‌های موجود متفاوت‌اند، حقوق و اعلامیه‌ها را دستی بازبینی و حفظ کنید. این فایل‌ها فقط مواد اقتباس‌شده از Pori AI Standard را پوشش می‌دهند؛ مجوزی برای کد مستقل پروژه مقصد تحمیل نمی‌کنند. در انتقال دستی اسکیل/الگو یا بازتوزیع نیز نسخه‌های لازم متن مجوز و انتساب را همراه کنید.

## ارتباط با پدیدآورنده

وب‌سایت رسمی: [baranai.ir](https://baranai.ir)؛ تلگرام: [@porbaba](https://t.me/porbaba). ابزارهای خط فرمان در `--help` این راه‌های ارتباطی را نمایش می‌دهند. فایل `PORI_SUPPORT.md` هنگام نصب الگوها به پروژه مقصد منتقل می‌شود. هیچ درخواست شبکه، ارسال داده، گزارش خودکار یا تغییری در خروجی عادی JSON ابزارها اضافه نشده است.
