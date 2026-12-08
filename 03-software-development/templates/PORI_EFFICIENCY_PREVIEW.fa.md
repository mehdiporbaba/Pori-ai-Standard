<div dir="rtl" lang="fa" align="right">

# Pori AI Standard — افزونه اختیاری Efficiency Preview v0.2


**وضعیت:** پیش‌نمایش افزایشی برای <span dir="ltr">Pori AI Standard 1.1.0-rc.1</span>. پنج ابزار جدید به‌همراه helper مشترک. Capsule و Index نسخه قبلی بدون تغییر می‌مانند. این افزونه درصد کاهش توکن، پذیرش محصول یا کاهش سهمیه اشتراک را تضمین نمی‌کند.

## اصول و نصب


- <span dir="ltr">Python 3.11+</span> و کتابخانه استاندارد؛ ابزارهای <span dir="ltr">`pori_local.py`</span> و <span dir="ltr">`pori_index.py`</span> موجود لازم‌اند. از ریشه مخزن استاندارد، ابزارها در <span dir="ltr">`03-software-development/tools/`</span> هستند؛ در پروژه پذیرنده که bootstrap قبلی را اجرا کرده، در <span dir="ltr">`tools/pori-standard/`</span> قرار می‌گیرند. آزمون را ابتدا در محیط آزمایشی اجرا کنید.
- هیچ Hook، daemon، proxy، MCP، اجرای خودکار، مدل/API اضافی، ارسال مستقل داده، پیکربندی سراسری Codex یا تغییر در AGENTS اجباری نیست. ابزارها فقط با فراخوانی صریح کار می‌کنند. helper موجود <span dir="ltr">`offline_guard`</span> رویدادهای audit مربوط به <span dir="ltr">socket/subprocess</span> و برخی اجرای پردازش را رد می‌کند؛ sandbox سیستم‌عامل یا تضمین علیه Python و محیط دست‌کاری‌شده نیست. روی دیسک واقعاً محلی و با Python مورد اعتماد اجرا شود.
- همه ابزارهای جدید فقط خواندنی‌اند؛ Index قدیمی برای <span dir="ltr">`refresh`</span> به cache محلی می‌نویسد. در پروژه پذیرنده، <span dir="ltr">Git ignore</span> و untracked بودن <span dir="ltr">`.pori-local/`</span> را بررسی کنید. دستورهای مثال را فقط در ترمینال محلی و پس از بررسی مسیرها اجرا کنید. فایل‌های ورودی خام، history، شواهد، fingerprintها و خروجی دارای مسیر را در Git عمومی قرار ندهید. خروجی‌هایی که به Codex ابری داده شوند ممکن است وارد Context آن شوند؛ فقط داده مجاز بازبینی‌شده را ارائه کنید.
- خروجی معمول JSON حداکثر 4096 بایت <span dir="ltr">UTF-8/ASCII-escaped</span> است. خروجی بیش از بودجه رد می‌شود؛ محدوده را محدود کنید. بایت معادل توکن نیست. <span dir="ltr">`refused`</span> یا <span dir="ltr">`unknown`</span> نتیجه موفقیت نیست. اجرای <span dir="ltr">`--help`</span> ممکن است متن راهنما بدهد.

در فرمان‌های زیر مسیر ابزارها برای ریشه مخزن استاندارد است. در پروژه پذیرنده پیشوند <span dir="ltr">`03-software-development/tools/`</span> را با <span dir="ltr">`tools/pori-standard/`</span> جایگزین کنید. هر فرمان PowerShell یک خط مستقل است.

</div>

## ۱. Token Intelligence — pori_usage.py


<div dir="rtl" lang="fa" align="right">

ورودی فقط یک فایل مشخص JSONL از یک invocation واحد <span dir="ltr">`codex exec --json`</span> است؛ ابزار Codex را اجرا نمی‌کند، پوشه session را نمی‌گردد و داده‌ای نمی‌فرستد. رویداد <span dir="ltr">`turn.completed.usage`</span> مبنای شمارش است. مستند مبنا: https://github.com/openai/codex/blob/main/sdk/typescript/src/events.ts و https://github.com/openai/codex/blob/main/codex-rs/exec/src/exec_events.rs . نسخه CLI خود را جداگانه احراز کنید.

</div>

```powershell
python -B 03-software-development/tools/pori_usage.py report .pori-local/usage-before.jsonl
```


```powershell
python -B 03-software-development/tools/pori_usage.py compare .pori-local/usage-before.jsonl .pori-local/usage-after.jsonl --comparable-reviewed
```


<div dir="rtl" lang="fa" align="right">

اگر پذیرش مستقل هر دو اجرا احراز شده باشد، <span dir="ltr">`--both-acceptance-passed`</span> صرفاً اعلام اپراتور است، نه اعتبارسنجی ابزار. برای یک نمونه ساختگی، ذخیره متن JSONL با <span dir="ltr">UTF-8</span> (BOM ابتدایی مجاز) کافی است. در <span dir="ltr">Windows PowerShell</span> قدیمی، redirect متنی ممکن است <span dir="ltr">UTF-16</span> ایجاد کند؛ فایل <span dir="ltr">UTF-8</span> واقعی تهیه کنید. نیازی به اجرای Codex برای تست واحد نیست.

- ورودی، ورودی cache، <span dir="ltr">cache write</span>، خروجی، <span dir="ltr">reasoning output</span> و ورودی uncached در صورت وجود داده گزارش می‌شوند. reasoning زیرمجموعه output و cached زیرمجموعه input است؛ دوباره جمع نمی‌شوند. <span dir="ltr">`observed_input_plus_output`</span> جمع ورودی و خروجی قابل مشاهده است، نه صورت‌حساب یا سهمیه.
- <span dir="ltr">missing/null</span> ناشناخته می‌ماند؛ چند turn، JSON نامعتبر، کلید تکراری یا شمارنده ناسازگار رد می‌شود. capture ناقص یا شکست‌خورده به معنای صفر توکن نیست. تعداد itemهای کامل‌شده فرمان، MCP، وب و تغییر فایل جدا گزارش می‌شود؛ تعداد واقعی همه ابزارها، Build، Retry و Compaction از این schema قابل اثبات نیست و null باقی می‌ماند.
- حد ورودی 256 MiB، حداکثر هر خط 8 MiB و 200000 خط. مقایسه فقط پس از تطبیق Task، مدل، effort، سورس، محیط، Context اولیه و معیار پذیرش؛ هزینه آماده‌سازی/نگهداری نیز باید حساب شود. گزارش کیفیت محصول یا هزینه API نیست.

</div>

## ۲. Smart Gate Planner — pori_gate_plan.py


<div dir="rtl" lang="fa" align="right">

تحلیل توصیه‌ای، نه اجرای Build یا Test. ابزار Git را اجرا نمی‌کند و snapshot را خودش تولید یا صحت/تازگی Git را مستقل احراز نمی‌کند. اپراتور snapshot مبتنی بر Git واقعی، تغییرات <span dir="ltr">staged/unstaged/untracked</span>، حذف و rename (هر دو مسیر)، HEAD، fingerprint کامل تغییرات مؤثر و fingerprint محیط/تنظیمات/<span dir="ltr">lockfile/</span>ابزارها را تهیه و بازبینی می‌کند. فایل‌های نمونه <span dir="ltr">`PORI_EFFICIENCY_GATE_POLICY.json.example`</span> و <span dir="ltr">`PORI_EFFICIENCY_GATE_SNAPSHOT.json.example`</span> عمداً <span dir="ltr">`reviewed:false`</span> و snapshot ناقص دارند؛ آنها را به نام جدید در <span dir="ltr">`.pori-local/`</span> کپی، مقادیر واقعی را وارد و فقط بعد از بررسی reviewed را true کنید. هیچ fingerprint نمونه را واقعی فرض نکنید.

</div>

```powershell
 git status --short; git rev-parse HEAD; git diff --stat; git diff --cached --stat
```


<div dir="rtl" lang="fa" align="right">

در صورت تهیه صریح فایل باینری Git <span dir="ltr">`status --porcelain=v1 -z --untracked-files=all`</span>، parser مسیرها (با <span dir="ltr">rename/copy</span>) اختیاری است؛ پس از بازبینی محرمانگی مسیرها:

</div>

```powershell
python -B 03-software-development/tools/pori_gate_plan.py paths .pori-local/status.z --reviewed-content
```


<div dir="rtl" lang="fa" align="right">

<span dir="ltr">`paths`</span> فقط پیشنهاد فهرست تغییرات است؛ وضعیت clean، کامل بودن snapshot و محتوای فایل‌ها را اثبات نمی‌کند. <span dir="ltr">Git path</span> غیر <span dir="ltr">UTF-8</span> یا نام ناسازگار با مسیر استاندارد رد می‌شود. از شمارش <span dir="ltr">`git diff --stat`</span> به‌عنوان fingerprint استفاده نکنید؛ تغییر محتوا در همان تعداد فایل می‌تواند fingerprint متفاوت داشته باشد. snapshot باید داده‌های ورودی لازم را از یک وضعیت ثابت پوشش دهد.

</div>

```powershell
python -B 03-software-development/tools/pori_gate_plan.py plan --project . --policy .pori-local/gate-policy.json --snapshot .pori-local/gate-snapshot.json --requested PACKAGE
```


<div dir="rtl" lang="fa" align="right">

برای مقایسه درخواست قبلی، JSON خروجی قبلی را به‌صورت فایل مجاز محلی نگه دارید و <span dir="ltr">`--prior .pori-local/prior-gate-plan.json`</span> اضافه کنید. <span dir="ltr">`--milestone`</span> فقط برای نقطهٔ عطف تأییدشده است. قوانین <span dir="ltr">glob case-sensitive</span> با <span dir="ltr">`fnmatch`</span> هستند و `*` می‌تواند `/` را نیز پوشش دهد؛ در Windows نیز policy را مطابق مسیر Git بازبینی کنید. اگر چند قاعده مطابق باشند، بالاترین گیت توصیه می‌شود. مسیر ناشناخته/ناقص/نامطمئن و snapshot خالی حداقل INTEGRATION. قاعده‌های حساس و packaging را صریحاً در policy بگنجانید؛ نمونه فقط آموزشی است. در اختلاف با استاندارد پایه یا الزام قانونی، مالی، علمی و امنیتی، قاعده سخت‌گیرانه‌تر حاکم است.

تطابق <span dir="ltr">request fingerprint</span> فقط نشانه تکرار درخواست است، نه شاهد اجرای قبلی، نه cache نتیجه آزمون و نه مجوز Skip. هیچ فرمان گیت یا Build اجرا نمی‌شود و همه خروجی‌ها <span dir="ltr">`automatic_skip:false`</span> دارند. اجرای واقعی طبق <span dir="ltr">`pori_gate.py`</span> قبلی و مجوزهای پروژه است.

</div>

## ۳. Capsule v0.2 — pori_capsule_v2.py


<div dir="rtl" lang="fa" align="right">

روی رسید/manifest و لاگ واقعی runner قبلی کار می‌کند. تا 512 MiB با خواندن Streaming، حداکثر 4 میلیون خط و 256 KiB در هر خط. لاگ طولانی‌تر یا نامعتبر رد می‌شود. inspect فقط اعداد، hash و شماره خطوط را نشان می‌دهد. شش نامزد اول و شش نامزد آخر <span dir="ltr">failure-like</span> و دو <span dir="ltr">warning-like</span> اول و آخر نگهداری می‌شوند؛ حد نهایی 16 شماره. پروفایل‌ها فقط الگوهای تشخیصی هستند و علت قطعی را اثبات نمی‌کنند.

</div>

```powershell
python -B 03-software-development/tools/pori_capsule_v2.py --project . --run-id RUN_ID --step 1 inspect --profile auto
```


<div dir="rtl" lang="fa" align="right">

پروفایل‌ها: <span dir="ltr">`auto`</span>, <span dir="ltr">`python`</span>, <span dir="ltr">`node`</span>, <span dir="ltr">`typescript`</span>, <span dir="ltr">`electron`</span>, <span dir="ltr">`powershell`</span>. برای expand، <span dir="ltr">SHA256</span> حاصل از inspect را جایگزین کنید و ابتدا مجاز بودن متن منتخب را بررسی کنید.

</div>

```powershell
python -B 03-software-development/tools/pori_capsule_v2.py --project . --run-id RUN_ID --step 1 expand --sha256 SHA256 --start 20 --count 10 --reviewed-content
```


<div dir="rtl" lang="fa" align="right">

هر expand حداکثر 40 خط، هر خط منتخب حداکثر 1024 بایت و سقف مشترک خروجی. برای اعتبار hash هر بار کل لاگ stream می‌شود؛ نه فشرده‌سازی معنایی و نه ذخیره cache. <span dir="ltr">`next_line`</span> ادامه انتخاب را نشان می‌دهد. هیچ اطلاعات خام در inspect و خطاهای عادی چاپ نمی‌شود، اصل شواهد تغییر نمی‌کند. فرمت سایر runnerها، <span dir="ltr">UTF-16</span>، خروجی خارج Pori و تشخیص تمام زبان‌ها پشتیبانی تضمین‌شده ندارد.

</div>

## ۴. Context Budget Inspector — pori_context.py


<div dir="rtl" lang="fa" align="right">

تنها فایل‌های انتخاب‌شده (حداکثر 16 فایل) با نام‌های <span dir="ltr">AGENTS.md</span>، <span dir="ltr">AGENTS.override.md</span>، <span dir="ltr">CURRENT_STATE.md</span>، <span dir="ltr">RUN_STATE.md</span>، <span dir="ltr">SKILL.md</span>، <span dir="ltr">ROADMAP.md</span>، <span dir="ltr">TEST_GATES.md</span>، <span dir="ltr">CI_POLICY.md</span> را اندازه می‌گیرد. حداکثر هر فایل 64 KiB، مجموع 256 KiB. هیچ متن دستوری منتشر یا بازنویسی نمی‌شود.

</div>

```powershell
python -B 03-software-development/tools/pori_context.py --project . --file AGENTS.md --file CURRENT_STATE.md --file .agents/skills/pori-efficient-development/SKILL.md --reviewed-files
```


<div dir="rtl" lang="fa" align="right">

<span dir="ltr">`--expected-head`</span> اختیاری فقط hash کامل روی خط دارای HEAD را با مقدار داده‌شده مقایسه می‌کند؛ تازگی Git را مستقلاً احراز نمی‌کند. تکرار خطوط پس از normalization به‌صورت شمارش تقریبی، نه تشخیص معنایی. metadata ساده دو فیلدی <span dir="ltr">name/description</span> و مسیر SKILL اندازه‌گیری تقریبی می‌شود؛ YAML پیچیده یا چندخطی unknown است. سقف‌های پیشنهادی محلی (مثلاً <span dir="ltr">AGENTS=4096</span> بایت، وضعیت=2048 بایت) حد رسمی Codex نیستند. هیچ قانون مهمی صرفاً برای کاهش حجم حذف نشود. بودجه توکن واقعی فقط با اندازه‌گیری جداگانه مشخص می‌شود.

</div>

## ۵. Index v0.2 — pori_index_v2.py


<div dir="rtl" lang="fa" align="right">

از cache نسخه قبلی استفاده می‌کند؛ تغییر فرمت cache یا refresh خودکار ندارد. پس از تأیید ignore و scope، فقط در صورت نیاز refresh قبلی اجرا شود:

</div>

```powershell
 git check-ignore -v -- .pori-local/code-index.json; git ls-files -- .pori-local
```


```powershell
python -B 03-software-development/tools/pori_index.py --project . refresh --scope src --approved-local-store
```


```powershell
python -B 03-software-development/tools/pori_index_v2.py --project . query --name calculate --path src --kind function --match exact --limit 8 --reviewed-scope
```


<div dir="rtl" lang="fa" align="right">

<span dir="ltr">`--match exact|prefix|contains`</span> برای نام <span dir="ltr">case-insensitive</span>، <span dir="ltr">`--path`</span> محدودکننده بخش مسیر و <span dir="ltr">`--kind`</span> نوع نماد. اگر نام حذف شود، path و kind هر دو لازم‌اند. هر صفحه حداکثر 24 نامزد را اعتبارسنجی و تا 12 نتیجه می‌دهد؛ <span dir="ltr">`--cursor`</span> را فقط از <span dir="ltr">`next_cursor`</span> همان query و همان cache استفاده کنید. cursor با <span dir="ltr">digest snapshot</span> و فیلترها مقید است، نه با تمام وضعیت Git؛ نتیجه تغییرکرده دوباره رد می‌شود. مسیرها و نام‌ها ممکن است محرمانه باشند؛ <span dir="ltr">`--reviewed-scope`</span> صرفاً اعلام بازبینی است. نتیجه خالی اثبات نبود نماد نیست؛ فایل‌های جدید/تغییریافته ممکن است refresh صریح لازم داشته باشند.

</div>

```powershell
python -B 03-software-development/tools/pori_index_v2.py --project . imports --path src/example.py --reviewed-content
```


<div dir="rtl" lang="fa" align="right">

حالت imports برای Python از AST و برای <span dir="ltr">JS/TS/JSX/TSX</span> از الگوهای تک‌خطی <span dir="ltr">import/export</span> استفاده می‌کند. وابستگی پویا، import چندخطی JS و graph واقعی/حل resolution را تضمین نمی‌کند. نام ماژول داده نامطمئن است. <span dir="ltr">`unfold`</span> قبلی همچنان با <span dir="ltr">SHA256</span> و مجوز متن استفاده شود. محدودیت‌های فایل، cache، تعداد نماد و زبان‌های Index قدیمی همچنان برقرارند.

## آزمون و انتشار


</div>

```powershell
python -B -m unittest discover -s 03-software-development/tests -p test_pori_efficiency_preview.py -v
```


<div dir="rtl" lang="fa" align="right">

در مقصد نصب‌شده: <span dir="ltr">`python -B -m unittest discover -s tools/pori-standard/tests -p test_pori_efficiency_preview.py -v`</span> . اجرای آزمایشی روی <span dir="ltr">Windows 10</span>، بررسی <span dir="ltr">NTFS/reparse</span>، اجرای کامل suite قبلی، آزمون مقایسه واقعی Codex و بازبینی انسانی پیش از merge لازم است. این پیش‌نمایش گیت‌های پایه و 60 بند موجود را تغییر نمی‌دهد.

</div>
