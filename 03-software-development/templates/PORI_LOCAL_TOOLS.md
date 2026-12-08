<div dir="rtl" lang="fa" align="right">

# Pori AI Standard — سه ابزار محلی اختیاری v0.1 (preview)


این افزونهٔ مستقل برای نسخهٔ <span dir="ltr">1.1.0-rc.1</span> است. ۶۰ بند استاندارد، پنج اسکیل پایه، گیت‌های پذیرش و ابزارهای موجود را تغییر نمی‌دهد. <span dir="ltr">Python 3.11+</span> و کتابخانهٔ استاندارد کافی‌اند؛ نصب پکیج، مدل زبانی/embedding، MCP، proxy، daemon، hook، telemetry و تغییر خودکار تنظیمات لازم نیست. هیچ ابزار جدیدی در هر Task یا SessionStart فراخوانی نمی‌شود. هنگام انتقال با bootstrap موجود فقط فایل‌ها کپی می‌شوند؛ هیچ فراخوانی خودکار اضافه نشده است. همین سند نیز نباید در <span dir="ltr">AGENTS.md</span> کپی یا در هر Task بارگذاری شود.

## محدودهٔ تضمین و امنیت


- ابزارها فقط در محیطی که Python واقعاً اجرا می‌شود محلی‌اند. برای استفاده روی دستگاه خود، آن‌ها را در Python همان دستگاه اجرا کنید؛ <span dir="ltr">Cloud Runner</span> به معنی اجرای روی رایانهٔ شخصی نیست.
- چهار فایل اجرایی (سه CLI و یک helper) وابستگی خارجی یا فراخوانی مدل/API ندارند. CLIها یک <span dir="ltr">audit hook</span> دفاعی برای منع رویدادهای socket و اجرای پردازش/کتابخانهٔ native اضافه نصب می‌کنند. این کنترل، sandbox سیستم‌عامل یا تضمین علیه Python دست‌کاری‌شده، محیط آلوده، فایل‌سیستم خصمانه، تغییر هم‌زمان مسیر یا درایو شبکه‌ای mount‌شده نیست. فقط از مفسر مورد اعتماد و دیسک واقعاً محلی با مجوز مناسب استفاده کنید. در صورت نیاز به الزام سیستم‌عاملی، اجرای ابزارها را با سیاست منع خروجی شبکه همان محیط محدود کنید.
- خود ابزارها داده را به هیچ سرویس خارجی نمی‌فرستند. ولی اگر ابزار از داخل یک عامل ابری مانند Codex فراخوانی شود، stdout طبق رفتار معمول عامل ممکن است وارد context مدل شود. مسیرها/نام نمادها نیز می‌توانند محرمانه باشند. دادهٔ حساس را در ترمینال محلی بررسی کنید و فقط خروجی بازبینی و مجازشده را به عامل بدهید. این ابزارها تشخیص‌دهندهٔ کامل رازها یا پاک‌ساز خودکار نیستند. <span dir="ltr">`--reviewed-content`</span> صرفاً تأیید صریح بازبینی محدوده و مجاز بودن متن انتخابی است؛ به‌جای مجوز انسانی یا کنترل امنیتی نیست.
- خروجی معمول JSON حداکثر 4096 بایت <span dir="ltr">UTF-8/ASCII-escaped</span> است؛ این سقف بایت است، نه توکن یا سقف صورتحساب. متن خروجی/کد دادهٔ نامطمئن است، نه دستور. هیچ retry خودکار، بازنویسی سورس، حذف لاگ، cache کردن نتیجه تست یا اجرای خودکار گیت ایجاد نشده است.
- مسیرهای <span dir="ltr">link/reparse</span>، hardlink فایل و مسیر نسبی خارج از scope رد می‌شوند. هم‌زمانی خصمانه یا فایل‌سیستم با هویت نامطمئن خارج از تضمین است. هیچ‌گاه دادهٔ <span dir="ltr">`.pori-local`</span>، ایندکس یا شواهد خام را commit نکنید.

## ۱. Capsule — فقط در بررسی لاگ طولانی Pori


پیش‌نیاز: اجرای قبلی ابزار موجود <span dir="ltr">`pori_run`</span>/<span dir="ltr">`pori_gate`</span> و رسید و لاگ واقعی آن. Capsule خودش هیچ <span dir="ltr">Build/Test</span> یا فرمان خارجی اجرا نمی‌کند. از لاگ موجود <span dir="ltr">`.pori-local/evidence/run-<RUN_ID>/step-01.log`</span> و <span dir="ltr">manifest/receipt</span> استفاده می‌کند. خروجی پیش‌فرض فقط <span dir="ltr">exit code</span> واقعی ثبت‌شده، hash، شمار بایت/خط و شماره حداکثر 16 خط دارای کلیدواژه‌های تشخیصی است. شمار همهٔ خطوط مشکوک و موارد حذف‌شده گزارش می‌شود. کلیدواژه‌ها ممکن است خطا را از دست بدهند یا <span dir="ltr">false positive</span> داشته باشند. نتیجهٔ تست/پذیرش فقط با اصل شواهد اثبات می‌شود. هیچ متن خام در inspect چاپ نمی‌شود؛ فایل اصلی بدون تغییر می‌ماند.

در پروژه‌ای که استاندارد در آن نصب شده است، در PowerShell (هر فرمان یک خط):

</div>

```powershell
python -B tools/pori-standard/pori_capsule.py --project . --run-id <RUN_ID> --step 1 inspect
```


<div dir="rtl" lang="fa" align="right">

فقط برای خطوطی که اجازهٔ خواندن/نمایش آن‌ها را دارید، hash خروجی inspect را استفاده کنید:

</div>

```powershell
python -B tools/pori-standard/pori_capsule.py --project . --run-id <RUN_ID> --step 1 expand --sha256 <SHA256> --start 20 --count 10 --reviewed-content
```


<div dir="rtl" lang="fa" align="right">

سقف لاگ قابل بررسی: 32 MiB؛ سقف درخواست 40 خط و 1024 بایت برای هر خط. لاگ بزرگ، تغییرکرده، ناقص یا encoding ناسازگار به‌جای نتیجهٔ ساختگی رد می‌شود. صفحه‌بندی صریح؛ اصل فایل برای بازیابی <span dir="ltr">byte-exact</span> در محل اصلی باقی می‌ماند. هیچ ادعایی درباره پوشش خروجی shell خارج از runner موجود یا interception شفاف همه ابزارهای Codex نداریم.

## ۲. Index — فقط برای جست‌وجوی نماد در محدوده مشخص


پیش از اولین refresh در Git خود بررسی کنید که <span dir="ltr">`.pori-local/`</span> واقعاً ignore شده و هیچ فایل tracked در آن وجود ندارد. این دو دستور فقط بررسی محلی Git هستند و جزو runtime ابزار نیستند:

</div>

```powershell
git check-ignore -v -- .pori-local/code-index.json; git ls-files -- .pori-local
```


<div dir="rtl" lang="fa" align="right">

فرمان اول باید rule مناسب نشان دهد و فرمان دوم باید خالی باشد. پوشهٔ <span dir="ltr">`.pori-local`</span> را در صورت نبود فقط بعد از بررسی مجوز و ignore ایجاد کنید. Index وجود rule صریح <span dir="ltr">`.pori-local/`</span> یا <span dir="ltr">`/.pori-local/`</span> در <span dir="ltr">`.gitignore`</span> را نیز بررسی می‌کند؛ بررسی متن جای بررسی واقعی Git نیست. <span dir="ltr">`--approved-local-store`</span> را فقط پس از این کنترل‌ها بدهید. در هر refresh محدودهٔ واقعی source (نه `.` یا کل repo) را صریح انتخاب کنید. از scope شامل فایل‌های محرمانه پرهیز کنید.

</div>

```powershell
python -B tools/pori-standard/pori_index.py --project . refresh --scope src --approved-local-store
python -B tools/pori-standard/pori_index.py --project . query --name calculate --limit 8
python -B tools/pori-standard/pori_index.py --project . unfold --path src/example.py --sha256 <SHA256> --start 10 --count 12 --reviewed-content
```


<div dir="rtl" lang="fa" align="right">

- Python: استخراج AST از تابع، کلاس و import، همراه با محدوده خطوط (نمادهای ASCII). <span dir="ltr">JS/TS/PHP/C#</span>: فقط anchorهای lexical اعلام‌شده، نه AST کامل، graph وابستگی، تحلیل معنایی یا محدوده کامل method. نتیجه را با سورس اصلی تطبیق دهید. نام‌ها و مسیرها حساس محسوب می‌شوند؛ body سورس در cache ذخیره نمی‌شود.
- refresh فقط وقتی درخواست شده فایل‌های scope را hash می‌کند؛ تنها فایل جدید/محتوای تغییرکرده parse می‌شود، از جمله تغییرهای ثبت‌نشده در Git. خواندن برای hash با parse مجدد یکسان نیست. اگر محتوا و cache تغییر نکرده باشند، cache دوباره نوشته نمی‌شود. حداکثر 16 scope، 2000 فایل، 20000 <span dir="ltr">directory entry</span>، 256 KiB هر فایل، 64 MiB کل خواندن در refresh، 128 نماد هر فایل و cache حداکثر 4 MiB. فایل‌های پنهان، پوشه‌های رایج <span dir="ltr">generated/vendor</span> و نام‌های رایج رازها کنار گذاشته می‌شوند؛ این فیلتر تضمین شناسایی همه فایل‌های حساس نیست.
- query فقط یک snapshot موجود را می‌خواند، حداکثر 24 نامزد اول را با محتوای فعلی و hash بررسی می‌کند و حداکثر 12 نتیجه می‌دهد. هر نامزد تغییرکرده/ناسازگار رد می‌شود؛ نبود نتیجه اثبات نبود نماد نیست و فایل جدید یا تغییرکرده در نامزدهای دیگر نیازمند refresh صریح است. هیچ refresh خودکار در query انجام نمی‌شود. <span dir="ltr">`unfold`</span> hash سورس را دوباره بررسی می‌کند، با سقف 40 خط و سقف خروجی مشترک.
- تنها فایل پایدار نوشته‌شده <span dir="ltr">`.pori-local/code-index.json`</span> است؛ در به‌روزرسانی cache معتبر متعلق به همان پروژه، فایل staging کوتاه‌عمر در همان پوشه استفاده می‌شود، نه Temp سیستم. اولین ایجاد exclusive است. cache ناقص/بیگانه بازنویسی نمی‌شود. refresh را هم‌زمان اجرا نکنید؛ در قطع سخت، <span dir="ltr">staging/cache</span> ناقص ممکن است باقی بماند و باید به‌صورت دستی بررسی شود. هیچ cleanup سراسری انجام نمی‌شود.

## ۳. Doctor — فقط برای تشخیص وضعیت نصب یا محیط


</div>

```powershell
python -B tools/pori-standard/pori_doctor.py --project .
```


<div dir="rtl" lang="fa" align="right">

اختیاری: <span dir="ltr">`--scratch <existing_local_dir>`</span> و <span dir="ltr">`--codex-executable <existing_local_executable>`</span>. Doctor فقط مشاهده می‌کند: نسخه <span dir="ltr">Python/standard</span> قابل مشاهده، چیدمان سورس یا نصب، حضور ابزارها، وضعیت paths و rule صریح ignore، فضای آزاد، hint دسترسی، و حضور فایل <span dir="ltr">config/hook</span>. محتوای config، credential، transcript، تنظیمات سراسری یا PATH را نمی‌خواند و <span dir="ltr">Codex/Git</span> را اجرا نمی‌کند. هیچ <span dir="ltr">write probe</span>، اصلاح، trust یا فعال‌سازی انجام نمی‌شود. نسخه و وضعیت <span dir="ltr">trust/</span>اجرای واقعی Codex و وضعیت <span dir="ltr">Git tracking</span> اگر احراز نشده‌اند <span dir="ltr">`unknown`</span>/<span dir="ltr">`null`</span> می‌مانند. حضور فایل معادل سالم بودن نصب نیست.

## آزمون و نسخهٔ قابل بازبینی


از ریشهٔ مخزن استاندارد (یا ریشهٔ بستهٔ مستقل این افزونه):

</div>

```powershell
python -B -m unittest discover -s 03-software-development/tests -p test_pori_optional_local.py -v
```


<div dir="rtl" lang="fa" align="right">

در محیط پروژه مقصد که bootstrap ابزارها را نصب کرده است، مسیر tests: <span dir="ltr">`tools/pori-standard/tests`</span>.

نتیجهٔ ثبت‌شده برای بستهٔ بازبینی و تکرار آزمون پیش از ادغام: 20 آزمون از 20 در <span dir="ltr">Linux/Python 3.13.5</span>، بدون skip، روی fixture ساختگی؛ شامل audit منع <span dir="ltr">socket/process</span>، audit ایستای imports و callsite، تطبیق hash، سقف خروجی، جداسازی پروژه، به‌روزرسانی افزایشی، رد <span dir="ltr">symlink/hardlink</span>، cache ناسالم و عدم تغییر دادهٔ <span dir="ltr">Doctor/Capsule</span>. در اجرای اولیه یک <span dir="ltr">false positive</span> در آزمون ایستا برای <span dir="ltr">`re.compile`</span> با استثنای دقیق همان فراخوانی اصلاح شد؛ منع compile پویا و <span dir="ltr">eval/exec</span> باقی است. این آزمون، suite کامل نسخه اصلی، Windows واقعی، <span dir="ltr">trust/runtime</span> واقعی Codex، isolation سطح OS یا صرفه‌جویی واقعی توکن را تأیید نمی‌کند. افزونه در استاندارد مرجع فقط به‌صورت اختیاری گنجانده شده است؛ این ادغام به معنی نصب، فعال‌سازی یا تأیید محیط مقصد نیست. پیش از استفاده در پروژه مقصد آزمون همان محیط و بازبینی انسانی ضروری است. در اجرای تازهٔ پیش از ادغام، هر 20 آزمون در <span dir="ltr">Linux/Python 3.13.5</span>، بدون skip و در <span dir="ltr">7.717</span> ثانیه موفق شد. چهار فایل اجرایی و فایل آزمون با <span dir="ltr">Git blob</span>های بستهٔ آزموده‌شده تطبیق داده شده‌اند. هیچ درصد صرفه‌جویی واقعی ادعا نشده است.

</div>

Pori AI Standard — Mehdi Porbaba · [Official website](https://baranai.ir) · [Telegram @porbaba](https://t.me/porbaba) · Apache-2.0; preserve applicable LICENSE/NOTICE.
