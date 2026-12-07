# Pori AI Standard — افزونه اختیاری Efficiency Preview v0.2

**وضعیت:** پیش‌نمایش افزایشی برای Pori AI Standard 1.1.0-rc.1. پنج ابزار جدید به‌همراه helper مشترک. Capsule و Index نسخه قبلی بدون تغییر می‌مانند. این افزونه درصد کاهش توکن، پذیرش محصول یا کاهش سهمیه اشتراک را تضمین نمی‌کند.

## اصول و نصب

- Python 3.11+ و کتابخانه استاندارد؛ ابزارهای `pori_local.py` و `pori_index.py` موجود لازم‌اند. از ریشه مخزن استاندارد، ابزارها در `03-software-development/tools/` هستند؛ در پروژه پذیرنده که bootstrap قبلی را اجرا کرده، در `tools/pori-standard/` قرار می‌گیرند. آزمون را ابتدا در محیط آزمایشی اجرا کنید.
- هیچ Hook، daemon، proxy، MCP، اجرای خودکار، مدل/API اضافی، ارسال مستقل داده، پیکربندی سراسری Codex یا تغییر در AGENTS اجباری نیست. ابزارها فقط با فراخوانی صریح کار می‌کنند. helper موجود `offline_guard` رویدادهای audit مربوط به socket/subprocess و برخی اجرای پردازش را رد می‌کند؛ sandbox سیستم‌عامل یا تضمین علیه Python و محیط دست‌کاری‌شده نیست. روی دیسک واقعاً محلی و با Python مورد اعتماد اجرا شود.
- همه ابزارهای جدید فقط خواندنی‌اند؛ Index قدیمی برای `refresh` به cache محلی می‌نویسد. در پروژه پذیرنده، Git ignore و untracked بودن `.pori-local/` را بررسی کنید. دستورهای مثال را فقط در ترمینال محلی و پس از بررسی مسیرها اجرا کنید. فایل‌های ورودی خام، history، شواهد، fingerprintها و خروجی دارای مسیر را در Git عمومی قرار ندهید. خروجی‌هایی که به Codex ابری داده شوند ممکن است وارد Context آن شوند؛ فقط داده مجاز بازبینی‌شده را ارائه کنید.
- خروجی معمول JSON حداکثر 4096 بایت UTF-8/ASCII-escaped است. خروجی بیش از بودجه رد می‌شود؛ محدوده را محدود کنید. بایت معادل توکن نیست. `refused` یا `unknown` نتیجه موفقیت نیست. اجرای `--help` ممکن است متن راهنما بدهد.

در فرمان‌های زیر مسیر ابزارها برای ریشه مخزن استاندارد است. در پروژه پذیرنده پیشوند `03-software-development/tools/` را با `tools/pori-standard/` جایگزین کنید. هر فرمان PowerShell یک خط مستقل است.

## ۱. Token Intelligence — pori_usage.py

ورودی فقط یک فایل مشخص JSONL از یک invocation واحد `codex exec --json` است؛ ابزار Codex را اجرا نمی‌کند، پوشه session را نمی‌گردد و داده‌ای نمی‌فرستد. رویداد `turn.completed.usage` مبنای شمارش است. مستند مبنا: https://github.com/openai/codex/blob/main/sdk/typescript/src/events.ts و https://github.com/openai/codex/blob/main/codex-rs/exec/src/exec_events.rs . نسخه CLI خود را جداگانه احراز کنید.

```powershell
python -B 03-software-development/tools/pori_usage.py report .pori-local/usage-before.jsonl
```

```powershell
python -B 03-software-development/tools/pori_usage.py compare .pori-local/usage-before.jsonl .pori-local/usage-after.jsonl --comparable-reviewed
```

اگر پذیرش مستقل هر دو اجرا احراز شده باشد، `--both-acceptance-passed` صرفاً اعلام اپراتور است، نه اعتبارسنجی ابزار. برای یک نمونه ساختگی، ذخیره متن JSONL با UTF-8 (BOM ابتدایی مجاز) کافی است. در Windows PowerShell قدیمی، redirect متنی ممکن است UTF-16 ایجاد کند؛ فایل UTF-8 واقعی تهیه کنید. نیازی به اجرای Codex برای تست واحد نیست.

- ورودی، ورودی cache، cache write، خروجی، reasoning output و ورودی uncached در صورت وجود داده گزارش می‌شوند. reasoning زیرمجموعه output و cached زیرمجموعه input است؛ دوباره جمع نمی‌شوند. `observed_input_plus_output` جمع ورودی و خروجی قابل مشاهده است، نه صورت‌حساب یا سهمیه.
- missing/null ناشناخته می‌ماند؛ چند turn، JSON نامعتبر، کلید تکراری یا شمارنده ناسازگار رد می‌شود. capture ناقص یا شکست‌خورده به معنای صفر توکن نیست. تعداد itemهای کامل‌شده فرمان، MCP، وب و تغییر فایل جدا گزارش می‌شود؛ تعداد واقعی همه ابزارها، Build، Retry و Compaction از این schema قابل اثبات نیست و null باقی می‌ماند.
- حد ورودی 256 MiB، حداکثر هر خط 8 MiB و 200000 خط. مقایسه فقط پس از تطبیق Task، مدل، effort، سورس، محیط، Context اولیه و معیار پذیرش؛ هزینه آماده‌سازی/نگهداری نیز باید حساب شود. گزارش کیفیت محصول یا هزینه API نیست.

## ۲. Smart Gate Planner — pori_gate_plan.py

تحلیل توصیه‌ای، نه اجرای Build یا Test. ابزار Git را اجرا نمی‌کند و snapshot را خودش تولید یا صحت/تازگی Git را مستقل احراز نمی‌کند. اپراتور snapshot مبتنی بر Git واقعی، تغییرات staged/unstaged/untracked، حذف و rename (هر دو مسیر)، HEAD، fingerprint کامل تغییرات مؤثر و fingerprint محیط/تنظیمات/lockfile/ابزارها را تهیه و بازبینی می‌کند. فایل‌های نمونه `PORI_EFFICIENCY_GATE_POLICY.json.example` و `PORI_EFFICIENCY_GATE_SNAPSHOT.json.example` عمداً `reviewed:false` و snapshot ناقص دارند؛ آنها را به نام جدید در `.pori-local/` کپی، مقادیر واقعی را وارد و فقط بعد از بررسی reviewed را true کنید. هیچ fingerprint نمونه را واقعی فرض نکنید.

```powershell
 git status --short; git rev-parse HEAD; git diff --stat; git diff --cached --stat
```

در صورت تهیه صریح فایل باینری Git `status --porcelain=v1 -z --untracked-files=all`، parser مسیرها (با rename/copy) اختیاری است؛ پس از بازبینی محرمانگی مسیرها:

```powershell
python -B 03-software-development/tools/pori_gate_plan.py paths .pori-local/status.z --reviewed-content
```

`paths` فقط پیشنهاد فهرست تغییرات است؛ وضعیت clean، کامل بودن snapshot و محتوای فایل‌ها را اثبات نمی‌کند. Git path غیر UTF-8 یا نام ناسازگار با مسیر استاندارد رد می‌شود. از شمارش `git diff --stat` به عنوان fingerprint استفاده نکنید؛ تغییر محتوا در همان تعداد فایل می‌تواند fingerprint متفاوت داشته باشد. snapshot باید داده‌های ورودی لازم را از یک وضعیت ثابت پوشش دهد.

```powershell
python -B 03-software-development/tools/pori_gate_plan.py plan --project . --policy .pori-local/gate-policy.json --snapshot .pori-local/gate-snapshot.json --requested PACKAGE
```

برای مقایسه درخواست قبلی، JSON خروجی قبلی را به صورت فایل مجاز محلی نگه دارید و `--prior .pori-local/prior-gate-plan.json` اضافه کنید. `--milestone` فقط برای نقطه عطف تأییدشده است. قوانین glob case-sensitive با `fnmatch` هستند و `*` می‌تواند `/` را نیز پوشش دهد؛ در Windows نیز policy را مطابق مسیر Git بازبینی کنید. اگر چند قاعده مطابق باشند، بالاترین گیت توصیه می‌شود. مسیر ناشناخته/ناقص/نامطمئن و snapshot خالی حداقل INTEGRATION. قاعده‌های حساس و packaging را صریحاً در policy بگنجانید؛ نمونه فقط آموزشی است. در اختلاف با استاندارد پایه یا الزام قانونی، مالی، علمی و امنیتی، قاعده سخت‌گیرانه‌تر حاکم است.

تطابق request fingerprint فقط نشانه تکرار درخواست است، نه شاهد اجرای قبلی، نه cache نتیجه آزمون و نه مجوز Skip. هیچ فرمان گیت یا Build اجرا نمی‌شود و همه خروجی‌ها `automatic_skip:false` دارند. اجرای واقعی طبق `pori_gate.py` قبلی و مجوزهای پروژه است.

## ۳. Capsule v0.2 — pori_capsule_v2.py

روی رسید/manifest و لاگ واقعی runner قبلی کار می‌کند. تا 512 MiB با خواندن Streaming، حداکثر 4 میلیون خط و 256 KiB در هر خط. لاگ طولانی‌تر یا نامعتبر رد می‌شود. inspect فقط اعداد، hash و شماره خطوط را نشان می‌دهد. شش نامزد اول و شش نامزد آخر failure-like و دو warning-like اول و آخر نگهداری می‌شوند؛ حد نهایی 16 شماره. پروفایل‌ها فقط الگوهای تشخیصی هستند و علت قطعی را اثبات نمی‌کنند.

```powershell
python -B 03-software-development/tools/pori_capsule_v2.py --project . --run-id RUN_ID --step 1 inspect --profile auto
```

پروفایل‌ها: `auto`, `python`, `node`, `typescript`, `electron`, `powershell`. برای expand، SHA256 حاصل از inspect را جایگزین کنید و ابتدا مجاز بودن متن منتخب را بررسی کنید.

```powershell
python -B 03-software-development/tools/pori_capsule_v2.py --project . --run-id RUN_ID --step 1 expand --sha256 SHA256 --start 20 --count 10 --reviewed-content
```

هر expand حداکثر 40 خط، هر خط منتخب حداکثر 1024 بایت و سقف مشترک خروجی. برای اعتبار hash هر بار کل لاگ stream می‌شود؛ نه فشرده‌سازی معنایی و نه ذخیره cache. `next_line` ادامه انتخاب را نشان می‌دهد. هیچ اطلاعات خام در inspect و خطاهای عادی چاپ نمی‌شود، اصل شواهد تغییر نمی‌کند. فرمت سایر runnerها، UTF-16، خروجی خارج Pori و تشخیص تمام زبان‌ها پشتیبانی تضمین‌شده ندارد.

## ۴. Context Budget Inspector — pori_context.py

تنها فایل‌های انتخاب‌شده (حداکثر 16 فایل) با نام‌های AGENTS.md، AGENTS.override.md، CURRENT_STATE.md، RUN_STATE.md، SKILL.md، ROADMAP.md، TEST_GATES.md، CI_POLICY.md را اندازه می‌گیرد. حداکثر هر فایل 64 KiB، مجموع 256 KiB. هیچ متن دستوری منتشر یا بازنویسی نمی‌شود.

```powershell
python -B 03-software-development/tools/pori_context.py --project . --file AGENTS.md --file CURRENT_STATE.md --file .agents/skills/pori-efficient-development/SKILL.md --reviewed-files
```

`--expected-head` اختیاری فقط hash کامل روی خط دارای HEAD را با مقدار داده‌شده مقایسه می‌کند؛ تازگی Git را مستقلاً احراز نمی‌کند. تکرار خطوط پس از normalization به‌صورت شمارش تقریبی، نه تشخیص معنایی. metadata ساده دو فیلدی name/description و مسیر SKILL اندازه‌گیری تقریبی می‌شود؛ YAML پیچیده یا چندخطی unknown است. سقف‌های پیشنهادی محلی (مثلاً AGENTS=4096 بایت، وضعیت=2048 بایت) حد رسمی Codex نیستند. هیچ قانون مهمی صرفاً برای کاهش حجم حذف نشود. بودجه توکن واقعی فقط با اندازه‌گیری جداگانه مشخص می‌شود.

## ۵. Index v0.2 — pori_index_v2.py

از cache نسخه قبلی استفاده می‌کند؛ تغییر فرمت cache یا refresh خودکار ندارد. پس از تأیید ignore و scope، فقط در صورت نیاز refresh قبلی اجرا شود:

```powershell
 git check-ignore -v -- .pori-local/code-index.json; git ls-files -- .pori-local
```

```powershell
python -B 03-software-development/tools/pori_index.py --project . refresh --scope src --approved-local-store
```

```powershell
python -B 03-software-development/tools/pori_index_v2.py --project . query --name calculate --path src --kind function --match exact --limit 8 --reviewed-scope
```

`--match exact|prefix|contains` برای نام case-insensitive، `--path` محدودکننده بخش مسیر و `--kind` نوع نماد. اگر نام حذف شود، path و kind هر دو لازم‌اند. هر صفحه حداکثر 24 نامزد را اعتبارسنجی و تا 12 نتیجه می‌دهد؛ `--cursor` را فقط از `next_cursor` همان query و همان cache استفاده کنید. cursor با digest snapshot و فیلترها مقید است، نه با تمام وضعیت Git؛ نتیجه تغییرکرده دوباره رد می‌شود. مسیرها و نام‌ها ممکن است محرمانه باشند؛ `--reviewed-scope` صرفاً اعلام بازبینی است. نتیجه خالی اثبات نبود نماد نیست؛ فایل‌های جدید/تغییریافته ممکن است refresh صریح لازم داشته باشند.

```powershell
python -B 03-software-development/tools/pori_index_v2.py --project . imports --path src/example.py --reviewed-content
```

حالت imports برای Python از AST و برای JS/TS/JSX/TSX از الگوهای تک‌خطی import/export استفاده می‌کند. وابستگی پویا، import چندخطی JS و graph واقعی/حل resolution را تضمین نمی‌کند. نام ماژول داده نامطمئن است. `unfold` قبلی همچنان با SHA256 و مجوز متن استفاده شود. محدودیت‌های فایل، cache، تعداد نماد و زبان‌های Index قدیمی همچنان برقرارند.

## آزمون و انتشار

```powershell
python -B -m unittest discover -s 03-software-development/tests -p test_pori_efficiency_preview.py -v
```

در مقصد نصب‌شده: `python -B -m unittest discover -s tools/pori-standard/tests -p test_pori_efficiency_preview.py -v` . اجرای آزمایشی روی Windows 10، بررسی NTFS/reparse، اجرای کامل suite قبلی، آزمون مقایسه واقعی Codex و بازبینی انسانی پیش از merge لازم است. این پیش‌نمایش گیت‌های پایه و 60 بند موجود را تغییر نمی‌دهد.
