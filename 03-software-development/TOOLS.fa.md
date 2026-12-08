<div dir="rtl" lang="fa" align="right">

# راهنمای ابزارهای استاندارد (Python 3.11+)


ابزارها وابستگی خارجی ندارند و برای پروژه‌های <span dir="ltr">Windows/Linux</span> طراحی شده‌اند؛ آزمون Windows واقعی قبل از استفاده الزامی است. فقط فرمان‌های بازبینی‌شده و همگام اجرا شوند. این ابزار sandbox یا <span dir="ltr">process-tree manager</span> نیست.

## نصب در پروژه مقصد

ابتدا کلون جداگانه خصوصی استاندارد و پروژه را آماده کن. از ریشه کلون استاندارد، در PowerShell یک خط:

</div>

    python -B .\03-software-development\tools\bootstrap.py --project "D:\MyProject"


<div dir="rtl" lang="fa" align="right">

پس از بازبینی فهرست، فقط فایل‌های مفقود را اضافه کن:

</div>

    python -B .\03-software-development\tools\bootstrap.py --project "D:\MyProject" --apply


<div dir="rtl" lang="fa" align="right">

AGENTS موجود را دستی merge کن. پیش از هر اجرای واقعی، محتوای <span dir="ltr">.pori-standard/.gitignore.example</span> را به <span dir="ltr">.gitignore</span> مقصد اضافه و عدم tracking خروجی را بررسی کن. اسکیل‌ها در <span dir="ltr">.agents/skills</span> و ابزارها در <span dir="ltr">tools/pori-standard</span> نصب می‌شوند. نمونه‌های <span dir="ltr">.codex</span> و CI غیرفعال باقی می‌مانند. <span dir="ltr">bootstrap overwrite</span> یا حذف ندارد؛ ارتقا نسخه باید با diff دستی صورت گیرد.

## اجرای نمونه بی‌خطر

از ریشه پروژه مقصد:

</div>

    python -B tools/pori-standard/pori_run.py run --joined -- python -B -c "print('synthetic smoke test')"


<div dir="rtl" lang="fa" align="right">

برای scratch اختصاصی D (نام پروژه و مسیر را عوض کن؛ باید درایو محلی سازگار، فضای کافی و ACL خصوصی داشته باشد):

</div>

    python -B tools/pori-standard/pori_run.py run --scratch-root "D:\DevScratch\Scratch\MyProject" --joined -- python -B -c "print('synthetic smoke test')"


<div dir="rtl" lang="fa" align="right">

ریشه بیرون پروژه باید تازه/خالی یا دارای marker همین پروژه باشد. مسیر پیش‌فرض <span dir="ltr">.pori-local/scratch</span> است؛ <span dir="ltr">.pori-local/evidence</span> شامل <span dir="ltr">manifest.json</span>، <span dir="ltr">step-</span>*<span dir="ltr">.log</span> و <span dir="ltr">receipt.json</span> است. <span dir="ltr">TEMP/TMP/TMPDIR</span> و <span dir="ltr">PORI_SCRATCH/PORI_EVIDENCE</span> فقط در محیط فرزند تنظیم می‌شوند. فرمان با argv و shell=False؛ روی Windows فایل <span dir="ltr">cmd/bat</span> رد می‌شود، از executable واقعی یا adapter بازبینی‌شده استفاده کن (برای npm، <span dir="ltr">node.exe</span> و مسیر دقیق <span dir="ltr">npm-cli.js</span>).

<span dir="ltr">--joined</span> یعنی adapter در تمام مسیرهای موفقیت منتظر فرزندان مانده و handleها را بسته است؛ روی <span dir="ltr">Windows wrapper</span> به‌تنهایی همه descendants یا <span dir="ltr">detached process</span> را اثبات نمی‌کند. اگر این قرارداد احراز نشده، پاک‌سازی را فعال نکن. <span dir="ltr">--keep</span> صریحاً کل scratch را حفظ می‌کند. <span dir="ltr">--preserve path/to/result.zip</span> فایل معمولی داخل scratch را با <span dir="ltr">SHA-256</span> به evidence منتقل می‌کند؛ برای چند فایل گزینه تکرار شود. پوشه‌های artifact را adapter به مقصد evidence مجاز صادر کند. خروجی‌ ضروری یا log را در scratch تنها نگذار.

در موفقیت با قرارداد joined، marker و identity و درخت بدون لینک بررسی و فقط همان run حذف می‌شود. در شکست، لغو، فایل قفل‌شده یا ابهام scratch حفظ می‌شود و receipt دلیل/exit را دارد. <span dir="ltr">hard kill</span>، race خصمانه، ACL نامطمئن یا ابزارهایی که محیط Temp را نادیده می‌گیرند خارج تضمین‌اند. هیچ پاک‌سازی سراسری انجام نمی‌شود. گزارش cleanup ناقص را مخفی نکن. پیش از حذف باقی‌مانده قدیمی، مالکیت، توقف process و نیاز شواهد را دستی احراز کن.

## بررسی read-only اجراهای باقی‌مانده


</div>

    python -B tools/pori-standard/pori_run.py inventory --scratch-root "D:\DevScratch\Scratch\MyProject"


<div dir="rtl" lang="fa" align="right">

این فرمان هیچ فایل قدیمی را حذف نمی‌کند و marker به تنهایی اثبات عدم استفاده نیست.

## گیت‌ها

از نمونه <span dir="ltr">.pori-standard/gates.json.example</span> یا profiles استفاده کن. همه پنج gate را با argv واقعی پروژه تکمیل و review کن. joined برای هر gate تنها پس از آزمون واقعی true؛ reviewed=true بعد از بازبینی همه فرمان‌ها. config پروژه را با نام <span dir="ltr">.pori-standard/gates.json</span> نگه دار. سپس:

</div>

    python -B tools/pori-standard/pori_gate.py FAST --config .pori-standard/gates.json --approved

    python -B tools/pori-standard/pori_gate.py PACKAGE --config .pori-standard/gates.json --approved --milestone


<div dir="rtl" lang="fa" align="right">

فرمان‌ها در یک run به ترتیب اجرا و در اولین شکست متوقف می‌شوند. <span dir="ltr">--approved</span> اعلام بازبینی محدوده و فرمان است، نه مجوز محصول؛ <span dir="ltr">PACKAGE/FINAL</span> نیاز به <span dir="ltr">--milestone</span> دارند. runner هیچ تستی را از cache قبول نمی‌کند و نتیجه صفر جای پذیرش نیست.

## آزمون خود ابزار

از ریشه استاندارد: <span dir="ltr">python -B -m unittest discover -s 03-software-development/tests -v</span>
از ریشه پروژه مقصد: <span dir="ltr">python -B -m unittest discover -s tools/pori-standard/tests -v</span>
آزمون bootstrap در نسخه نصب‌شده که installer کپی نمی‌شود، skip موجه دارد. Windows، junction واقعی، فایل قفل‌شده واقعی و لغو واقعی فرآیند باید در محیط مقصد تکمیل شوند. برای PowerShell فرمان‌ها تک‌خطی باشند.

## تصمیم‌گیری آفلاین CI

ابتدا رسید کوتاه و پاک‌سازی‌شده را مطابق <span dir="ltr">schemas/ci-receipt.schema.json</span> و نمونه <span dir="ltr">examples/ci/ci-receipt.json.example</span> بساز. دسته شکست باید از شاهد واقعی تعیین شود، نه حدس مدل. در پروژه مقصد (پس از انتقال ابزار):

</div>

    python -B tools/pori-standard/ci_triage.py .pori-local/ci-receipt.json

<div dir="rtl" lang="fa" align="right">

خروجی action فقط توصیه است؛ exit صفر یعنی رسید قابل پردازش است نه CI سبز. ابزار شبکه، rerun، cancel، merge یا deploy ندارد و متن شاهد خام را چاپ نمی‌کند. سقف ورودی ۶۴ KiB و هر شرح خطا ۶۰۰ نویسه است. از <span dir="ltr">CI_POLICY</span> و <span dir="ltr">CI_FAILURE_REPORT</span> برای بازبینی انسانی استفاده کن.

## حفظ مجوز در پروژه مقصد


bootstrap با همان <span dir="ltr">copy-missing-only</span>، نسخه‌های <span dir="ltr">`templates/LICENSE`</span> و <span dir="ltr">`templates/NOTICE`</span> را در <span dir="ltr">`.pori-standard/LICENSE`</span> و <span dir="ltr">`.pori-standard/NOTICE`</span> پروژه مقصد کپی می‌کند. فایل مجوز پروژه مقصد بازنویسی نمی‌شود. اگر فایل‌های موجود متفاوت‌اند، حقوق و اعلامیه‌ها را دستی بازبینی و حفظ کنید. این فایل‌ها فقط مواد اقتباس‌شده از <span dir="ltr">Pori AI Standard</span> را پوشش می‌دهند؛ مجوزی برای کد مستقل پروژه مقصد تحمیل نمی‌کنند. در انتقال دستی اسکیل/الگو یا بازتوزیع نیز نسخه‌های لازم متن مجوز و انتساب را همراه کنید.

## ارتباط با پدیدآورنده


وب‌سایت رسمی: <span dir="ltr">[baranai.ir](https://baranai.ir)</span>؛ تلگرام: <span dir="ltr">[@porbaba](https://t.me/porbaba)</span>. ابزارهای خط فرمان در <span dir="ltr">`--help`</span> این راه‌های ارتباطی را نمایش می‌دهند. فایل <span dir="ltr">`PORI_SUPPORT.md`</span> هنگام نصب الگوها به پروژه مقصد منتقل می‌شود. هیچ درخواست شبکه، ارسال داده، گزارش خودکار یا تغییری در خروجی عادی JSON ابزارها اضافه نشده است.

</div>
