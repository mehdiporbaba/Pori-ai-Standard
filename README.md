# Pori AI Standard


**My Choice Your Goals**

**An evidence-driven engineering standard for efficient AI-assisted software development.**

<div dir="rtl" lang="fa" align="right">

استاندارد مستقل مهندسی نرم‌افزار برای توسعهٔ پروژه‌ها با عامل‌های هوش مصنوعی، مدیریت Context و مصرف منابع، جلوگیری از دوباره‌کاری و حفظ کیفیت، امنیت و قابلیت ردیابی.

</div>

> Created and maintained by **[Mehdi Porbaba (@mehdiporbaba)](https://github.com/mehdiporbaba)**.
>
> **Core:** 1.1.0-rc.1 · **Optional extensions:** Adaptive Memory v1.0, Local Tools v0.1, Efficiency Preview v0.2, Evidence-driven Optimization 1.2 review preview · **Python:** 3.11+ · **License:** [Apache-2.0](LICENSE) / [NOTICE](NOTICE)

<div dir="rtl" lang="fa" align="right">

<span dir="ltr">[English overview](#english-overview)</span> · [راهنمای فارسی](#persian-guide) · <span dir="ltr">[Quick start](#quick-start)</span> · <span dir="ltr">[Tools](#tools)</span> · <span dir="ltr">[Validation](#validation)</span> · <span dir="ltr">[Support](#support)</span> · <span dir="ltr">[License](#license)</span>

</div>

---


## English overview


Pori AI Standard is an open-source, technology-independent development methodology, a set of reusable agent skills and a collection of local Python utilities. It is designed primarily for Codex-assisted engineering and can be adapted to other coding workflows after reviewing their capabilities.

**The goal is to spend fewer resources on unnecessary work without weakening the evidence required for a correct result.** It is not a new AI model, a replacement for Codex, an API gateway, or a token-compression service.

| Component | Purpose |
| --- | --- |
| [60-rule engineering standard](03-software-development/STANDARD.fa.md) | Establish repeatable planning, development, verification and acceptance rules. |
| [Five task-driven agent skills](03-software-development/.agents/skills/) | Load relevant instructions on demand; avoid routine memory growth. |
| [Build and test gates](03-software-development/templates/TEST_GATES.md) | Choose appropriate verification scope while preserving mandatory checks. |
| [Local runner and evidence](03-software-development/TOOLS.fa.md) | Isolate temporary files and retain logs, receipts and required artifacts. |
| [CI/CD policy](03-software-development/CI_CD_STANDARD.fa.md) | Diagnose failures from evidence; avoid blind retries and obsolete development runs. |
| [Adaptive Memory](03-software-development/.agents/skills/pori-adaptive-memory/README.fa.md) | Convert verified, reusable failure lessons into discoverable controls. |
| [Local Tools v0.1](03-software-development/templates/PORI_LOCAL_TOOLS.md) | Capsule, Index and Doctor: bounded inspection, navigation and environment checks. |
| [Efficiency Preview v0.2](03-software-development/templates/PORI_EFFICIENCY_PREVIEW.fa.md) | Usage reporting, advisory gate planning, streaming log analysis, context auditing and indexed code navigation. |
| [Evidence-driven Optimization 1.2](03-software-development/templates/PORI_EVIDENCE_PREVIEW.fa.md) | Explicit capture, paired pilot analysis, compact AGENTS, pinned read-only policy and checkpoint checks; review preview. |


### Why Pori?


- Avoid repeated full builds, oversized logs, unnecessary repository reads and unbounded instruction files.
- Keep project and run state concise; resume from verified checkpoints rather than replaying completed work.
- Use deterministic local utilities where possible instead of adding another model or network service.
- Preserve original evidence, mandatory regression tests, domain-specific controls and explicit release approval.
- Keep optional features opt-in. No required hook, daemon, proxy, MCP server or global Codex configuration is introduced by the optional utilities.

**Current status:** the 1.2 evidence-driven review preview keeps the 60-rule core count and existing optional tools, refines selected rules, and prioritizes measured efficiency over feature expansion. The core compatibility version remains 1.1.0-rc.1. The reconstructed Linux candidate passed 57 synthetic v0.2/evidence regressions; the full checkout suite, Windows validation and actual Codex paired pilot are outstanding. No measured token, cost, quota or break-even claim. See [validation](03-software-development/VALIDATION_EVIDENCE_PREVIEW.md).

For English-speaking contributors, the Python CLI help, skill instructions and [v0.2 validation report](03-software-development/VALIDATION_EFFICIENCY_PREVIEW.md) provide a starting point. The detailed engineering standard and most adoption documentation are currently in Persian.

---


## Persian guide


<div dir="rtl" lang="fa" align="right">

### ۱. فلسفه و هدف پروژه


<span dir="ltr">Pori AI Standard</span> برای تیم‌ها و توسعه‌دهندگانی طراحی شده است که می‌خواهند از عامل‌های برنامه‌نویسی مانند Codex در پروژه‌های واقعی استفاده کنند، اما با مشکلاتی نظیر افزایش Context، مصرف نامشخص توکن، Build و Test تکراری، انباشت فایل موقت، گم‌شدن وضعیت کار و تکرار خطاهای قبلی روبه‌رو هستند.

اصل طراحی این است: **کار قطعی را به ابزار قطعی بسپار؛ فقط اطلاعات مرتبط را به مدل ارائه کن؛ صحت نتیجه را مستقل از هزینهٔ اجرا اثبات کن.**

این استاندارد در پروژه‌های کوچک، پروژه‌های چندماژولی، نرم‌افزار دسکتاپ، وب و جریان‌های توسعهٔ طولانی قابل تطبیق است. نمونه‌هایی برای <span dir="ltr">Python/SQLite</span>، <span dir="ltr">Node/Electron</span>، <span dir="ltr">.NET</span> و <span dir="ltr">PHP/WordPress</span> ارائه شده‌اند؛ این نمونه‌ها به معنی تأیید عملیاتی همهٔ فناوری‌ها نیستند.

| مسئله | رویکرد Pori |
| --- | --- |
| خواندن چندبارهٔ کل مخزن | AGENTS کوتاه، جست‌وجوی هدفمند، Index اختیاری |
| Context طولانی و Compaction | وضعیت جاری مختصر و Checkpoint قابل تطبیق با Git |
| ساخت مکرر بستهٔ نصب | گیت‌های متناسب با تغییر و نقطهٔ عطف |
| لاگ حجیم | ذخیرهٔ اصل شواهد و نمایش محدود با Capsule |
| تکرار خطاهای پرهزینه | حافظهٔ گزینشی، تست رگرسیون و کنترل قابل کشف |
| CI شکست‌خورده | تشخیص اولین خطای واقعی و Retry محدود به شرایط مجاز |
| فایل‌های موقت حجیم | scratch اختصاصی هر اجرا و پاک‌سازی مشروط به ایمنی |
| نبود معیار مصرف | ثبت Usage قابل مشاهده و مقایسهٔ قبل/بعد |
| کاهش کیفیت برای صرفه‌جویی | حفظ تست، ضدآزمون، امنیت و پذیرش مستقل |


### ۲. معماری استاندارد


</div>

~~~text
Pori AI Standard 1.1.0-rc.1
|
+-- Core: 60 engineering rules
|   +-- Planning / architecture / project adoption
|   +-- Context / state / checkpoints
|   +-- Build and test gates / scratch / evidence
|   +-- CI/CD / security / acceptance
|
+-- 5 on-demand agent skills
|   +-- Efficient development / cleanup / handoff / CI triage
|   +-- Optional adaptive memory v1.0
|
+-- Core local utilities
|   +-- Bootstrap / run / gate / CI triage
|   +-- Inactive hook and configuration examples
|
+-- Optional Local Tools v0.1
|   +-- Capsule / Index / Doctor
|
+-- Optional Efficiency Preview v0.2
    +-- Token Intelligence
    +-- Smart Gate Planner
    +-- Capsule v0.2
    +-- Context Budget Inspector
    +-- Index v0.2
~~~


<div dir="rtl" lang="fa" align="right">

نسخه‌های جدید Capsule و Index در کنار نسخه‌های قبلی قرار دارند. <span dir="ltr">Index v0.2</span> از Cache نسخهٔ قبلی استفاده می‌کند. ابزارهای جدید و راهنمای آن‌ها در هر Task یا SessionStart به‌صورت اجباری اجرا یا خوانده نمی‌شوند.

### ۳. استاندارد ۶۰ بندی توسعه


[متن کامل استاندارد](03-software-development/STANDARD.fa.md) مرجع الزامات است. جدول زیر فقط نقشهٔ مطالعهٔ گزینشی آن است، نه جایگزین قواعد:

| بخش | بندها | محور |
| --- | --- | --- |
| A | <span dir="ltr">01–05</span> | شروع یا پذیرش پروژه، بررسی وضعیت واقعی و جلوگیری از بازنویسی کار موجود |
| B | <span dir="ltr">06–10</span> | گیت‌های <span dir="ltr">Build/Test</span> و جلوگیری از اجرای سنگین غیرضروری |
| C | <span dir="ltr">11–24</span> | فضای دیسک، Temp، مالکیت scratch و حفظ شواهد |
| D | <span dir="ltr">25–38</span> | Context، توکن، Checkpoint، Resume، caching و reasoning متناسب با ریسک |
| E | <span dir="ltr">39–43</span> | اسکیل‌ها، ابزارهای قطعی، ارزیابی وابستگی و حفاظت اطلاعات |
| F | <span dir="ltr">44–48</span> | سنجش قبل/بعد، ثبت نتیجه و ادامهٔ رودمپ |
| G | <span dir="ltr">49–60</span> | <span dir="ltr">CI/CD</span>، تریگرها، Retry، provenance، concurrency و معیار پذیرش |


[جدول پوشش و ردیابی بندها](03-software-development/TRACEABILITY.md) · [استاندارد CI/CD](03-software-development/CI_CD_STANDARD.fa.md)

در تعارض با الزام واقعی امنیت، صحت مالی یا علمی، قانون، قرارداد یا قواعد سخت‌گیرانه‌تر پروژه، کنترل سخت‌گیرانه‌تر باید حفظ شود.

### ۴. گیت‌های توسعه و کنترل Build


| Gate | چه زمانی؟ | چه چیزی باید احراز شود؟ |
| --- | --- | --- |
| FAST | هر تغییر کوچک مرتبط | نحو، lint، type و بررسی سریع ساختار |
| MODULE | تغییر رفتار یا ماژول | رفتار تغییرکرده، وابستگی مرتبط و تست منفی |
| INTEGRATION | پایان موج، تغییر مشترک، ریسک یا دامنهٔ نامطمئن | صحت تعامل ماژول‌ها و مجموعهٔ مرتبط تست‌ها |
| PACKAGE | نقطهٔ عطف یا تغییر مؤثر بر بسته‌بندی | بستهٔ واقعی، نصب یا readback و کنترل artifact |
| FINAL | پذیرش نهایی | رگرسیون، شواهد مستقل و تأیید مسئول پذیرش |


FAST به‌تنهایی برای تغییر رفتار کافی نیست. گیت‌های حساس باید به‌موقع اجرا شوند. هیچ تستی صرفاً برای کم‌کردن مصرف توکن حذف یا به نتیجهٔ cacheشده تبدیل نمی‌شود. نتیجهٔ موفق runner یا CI معادل پذیرش محصول نیست.

برخلاف اجرای مستقیم گیت، <span dir="ltr">Smart Gate Planner</span> فقط توصیهٔ قابل بازبینی ارائه می‌دهد. تشخیص درخواست تکراری به معنی اثبات اجرای موفق پیشین نیست.

### ۵. اسکیل‌های تخصصی


اسکیل‌ها در مسیر <span dir="ltr">`.agents/skills/`</span> پروژهٔ پذیرنده قرار می‌گیرند. فقط اسکیل مرتبط با کار انتخاب شود؛ metadata اسکیل‌ها ممکن است در عامل میزبان سربار اولیه ایجاد کند، اما متن کامل همهٔ اسکیل‌ها نباید بی‌دلیل بارگذاری شود.

| Skill | کاربرد و زمان استفاده |
| --- | --- |
| <span dir="ltr">[pori-efficient-development](03-software-development/.agents/skills/pori-efficient-development/SKILL.md)</span> | برنامه‌ریزی و پیاده‌سازی تغییر کد، انتخاب تست متناسب و جلوگیری از Build تکراری |
| <span dir="ltr">[pori-task-cleanup](03-software-development/.agents/skills/pori-task-cleanup/SKILL.md)</span> | کارهایی که فایل موقت تولید می‌کنند؛ حفظ artifact و پاک‌سازی اجرای متعلق به پروژه |
| <span dir="ltr">[pori-context-handoff](03-software-development/.agents/skills/pori-context-handoff/SKILL.md)</span> | Task طولانی، Compaction یا Resume؛ ادامه از وضعیت و شواهد معتبر |
| <span dir="ltr">[pori-ci-triage](03-software-development/.agents/skills/pori-ci-triage/SKILL.md)</span> | شکست CI، تغییر چرخهٔ اجرا یا تصمیم دربارهٔ Retry |
| <span dir="ltr">[pori-adaptive-memory](03-software-development/.agents/skills/pori-adaptive-memory/SKILL.md)</span> | Recall، ثبت تجربهٔ تأییدشدهٔ پرهزینه یا Distillation؛ نه برای گزارش روتین هر Task |


### ۶. حافظهٔ تطبیقی مهندسی v1.0


هدف حافظهٔ تطبیقی، تبدیل تجربهٔ ارزشمند به کنترل مهندسی قابل استفادهٔ مجدد است، نه ثبت همهٔ گفتگوها یا افزایش نامحدود حافظه.

- <span dir="ltr">**Recall:**</span> جست‌وجوی دقیق بر اساس علامت خطا یا مسیر مرتبط، با حداکثر سه یادداشت و ۳ KiB خروجی.
- <span dir="ltr">**Learn:**</span> ثبت گزینشی علت احرازشده؛ تست رگرسیون، assertion و guard بر افزودن متن تکراری اولویت دارند.
- <span dir="ltr">**Distill:**</span> ادغام بازبینی‌شدهٔ قواعد هم‌خانواده با حفظ علت، استثناها، شناسه و شواهد؛ بدون حذف خودکار.
- بودجهٔ طراحی: ۳۲ رکورد فعال، آستانهٔ بازبینی ۲۴، Index حداکثر ۱۶ KiB و هر یادداشت حداکثر ۱۲۰۰ بایت.

کار موفق معمولی، تایپوی یک‌باره و خلاصهٔ عادی نشست نیاز به ثبت حافظه ندارند. حافظه نباید کنترل‌های الزامی پروژه را جایگزین کند.

[راهنمای کامل حافظهٔ تطبیقی](03-software-development/.agents/skills/pori-adaptive-memory/README.fa.md) · [ارزیابی اختیاری رفتار و مصرف واقعی](03-software-development/.agents/skills/pori-adaptive-memory/references/eval.md)

</div>

---


## Evidence-driven Optimization 1.2 — review preview


- **Measurement first:** opt-in `pori_capture.py` captures a single explicitly authorized existing Codex CLI invocation; `pori_evidence.py` parses local JSONL, reports acceptance, incomplete runs and paired task statistics. No hidden or extra model call.
- **Stable context:** root/template AGENTS each under 1024 bytes in the candidate; changing state is separate. Prior controls remain in the on-demand policy. Provider caching and rendered-context tokens are not controlled by Pori.
- **Mechanical priorities:** Capsule, verified handoff, bounded hash-aware reads; pinned policy reduces repeat approval only for the exact previously reviewed content. Index, Gate Planner, Adaptive Memory and Doctor remain optional experiments; native tools first for simple work.
- **Evidence gate:** at least 20 distinct comparable tasks, two AB/BA paired repetitions per task, all acceptance checks passed and one measurement stratum; real setup and extra maintenance costs needed for a break-even estimate. A small or incomplete pilot is only a case study. No actual paired Codex pilot has been executed.

<div dir="rtl" lang="fa" align="right">

[راهنمای اجرایی فارسی](03-software-development/templates/PORI_EVIDENCE_PREVIEW.fa.md) · [قواعد کامل کاربردی](03-software-development/templates/PORI_ENGINEERING_POLICY.md) · [شواهد و محدودیت‌ها](03-software-development/VALIDATION_EVIDENCE_PREVIEW.md)

ابزارها فقط با انتخاب صریح کاربر اجرا می‌شوند. گیت Context محلی و اختیاری است؛ CI، Hook، مدل یا API اضافی فعال نشده است. Wrapper اجرای Codex موجود را ثبت می‌کند و رفتار شبکه‌ای معمول Codex تابع محیط خودش است. هیچ ادعای کاهش هزینه یا توکن واقعی نداریم. این نسخه نیازمند بازبینی مستقل است.

</div>

---


## Quick start


<div dir="rtl" lang="fa" align="right">

### Prerequisites | پیش‌نیازها


- Git و <span dir="ltr">Python 3.11+</span> از منبع مورد اعتماد.
- یک Checkout جداگانه از استاندارد و یک Checkout مستقل از پروژهٔ مقصد.
- امکان بازبینی فایل‌های موجود، مجوز دسترسی محلی و فضای کافی برای <span dir="ltr">scratch/evidence</span>.
- آشنایی با فرمان‌های واقعی <span dir="ltr">Build/Test</span> پروژه. برای استفاده از Codex، نصب و دسترسی معتبر آن جداگانه لازم است؛ Pori آن را نصب یا پیکربندی سراسری نمی‌کند.

</div>

Python utilities use the standard library. The project-specific build/test commands may have their own dependencies and network behavior; the Pori runner is not an OS sandbox.

### 1. Clone the preview branch


<div dir="rtl" lang="fa" align="right">

فرمان‌های زیر به همین شاخهٔ پیش‌نمایش اشاره دارند؛ برای استفادهٔ قابل تکرار در پروژه، پس از بازبینی commit دقیق را ثبت کنید. دریافت مخزن از GitHub به شبکه نیاز دارد، اما ابزارهای تحلیلی اختیاری پس از دریافت برای اجرای محلی طراحی شده‌اند.

</div>

~~~powershell
git clone --branch feature/pori-evidence-v12 https://github.com/mehdiporbaba/Pori-ai-Standard.git
cd Pori-ai-Standard
git rev-parse HEAD
python --version
~~~


### 2. Choose an adoption path


<div dir="rtl" lang="fa" align="right">

| پروژه | راهنمای لازم |
| --- | --- |
| پروژهٔ جدید | <span dir="ltr">[START_NEW_PROJECT.fa.md](03-software-development/START_NEW_PROJECT.fa.md)</span> |
| پروژهٔ موجود | <span dir="ltr">[ADOPT_EXISTING_PROJECT.fa.md](03-software-development/ADOPT_EXISTING_PROJECT.fa.md)</span> |
| ارتقا از <span dir="ltr">1.0</span> | <span dir="ltr">[UPGRADE_FROM_1.0.fa.md](03-software-development/UPGRADE_FROM_1.0.fa.md)</span> |


پروژهٔ موجود را با <span dir="ltr">AUDIT_ONLY</span> آغاز کنید: HEAD، شاخه، PR مرتبط، تغییرات local، AGENTS قبلی، ابزارها، وابستگی‌ها، گیت‌ها و شواهد موجود را بررسی کنید. از تغییرات ثبت‌نشده محافظت کنید.

</div>

### 3. Preview installation (dry run)


<div dir="rtl" lang="fa" align="right">

از ریشهٔ مخزن استاندارد، مسیر نمونه را با مسیر واقعی پروژهٔ جداگانه جایگزین کنید. هر فرمان PowerShell یک خط مستقل است.

</div>

~~~powershell
python -B 03-software-development/tools/bootstrap.py --project "D:/MyProject"
~~~


<div dir="rtl" lang="fa" align="right">

این فرمان فقط فهرست فایل‌هایی را که باید نگه داشته یا کپی شوند نمایش می‌دهد. پس از بررسی diff و احراز مجوز:

</div>

~~~powershell
python -B 03-software-development/tools/bootstrap.py --project "D:/MyProject" --apply
~~~


<div dir="rtl" lang="fa" align="right">

Bootstrap فقط فایل‌های مفقود را اضافه می‌کند؛ فایل موجود را overwrite یا حذف نمی‌کند و ابزار اختیاری، CI، Hook یا تنظیمات سراسری Codex را فعال نمی‌کند.

**پس از انتقال:** فایل‌های AGENTS و gitignore موجود را دستی تطبیق دهید؛ <span dir="ltr">`.pori-standard/.gitignore.example`</span> را بررسی کنید؛ فرمان‌های واقعی گیت‌ها را تنظیم کنید؛ و پیش از استفاده از scratch یا cache، تأیید کنید که <span dir="ltr">`.pori-local/`</span> واقعاً ignore شده و فایل tracked در آن وجود ندارد.

</div>

~~~powershell
git -C "D:/MyProject" check-ignore -v -- .pori-local/code-index.json
git -C "D:/MyProject" ls-files -- .pori-local
~~~


<div dir="rtl" lang="fa" align="right">

فرمان دوم باید خالی باشد. صرف وجود یک rule در فایل gitignore به معنی بررسی واقعی Git نیست.

</div>

### 4. Validate before real use


<div dir="rtl" lang="fa" align="right">

از ریشهٔ مخزن استاندارد، مجموعهٔ ابزارهای <span dir="ltr">v0.2</span> را روی fixture ساختگی امتحان کنید:

</div>

~~~powershell
python -B -m unittest discover -s 03-software-development/tests -p test_pori_efficiency_preview.py -v
~~~


<div dir="rtl" lang="fa" align="right">

پس از بررسی سایر آزمون‌ها در بخش <span dir="ltr">[Validation](#validation)</span>، در پروژهٔ پذیرنده یک اجرای آزمایشی محدود با adapter بازبینی‌شده انجام دهید. قبل از استفادهٔ عملی Windows، رفتار فایل‌سیستم، فرایندهای فرزند، قفل فایل و <span dir="ltr">junction/reparse</span> را احراز کنید.

</div>

### 5. Start or resume a task


<div dir="rtl" lang="fa" align="right">

از <span dir="ltr">[TASK.fa.md](03-software-development/prompts/TASK.fa.md)</span> و <span dir="ltr">[RESUME.fa.md](03-software-development/prompts/RESUME.fa.md)</span> به‌عنوان الگوی اختیاری استفاده کنید. در کار طولانی، وضعیت جاری و NEXT را ثبت کنید، با <span dir="ltr">HEAD/diff</span> و شواهد تطبیق دهید و سپس ادامه دهید. تمام این README را داخل AGENTS یا Prompt دائمی کپی نکنید.

</div>

---


## Tools


<div dir="rtl" lang="fa" align="right">

### ابزارهای اجرایی پایه (Core)


| Tool | وظیفه |
| --- | --- |
| <span dir="ltr">[bootstrap.py](03-software-development/tools/bootstrap.py)</span> | نصب <span dir="ltr">dry-run</span> و <span dir="ltr">copy-missing-only</span> |
| <span dir="ltr">[pori_run.py](03-software-development/tools/pori_run.py)</span> | اجرای فرمان بازبینی‌شده، scratch اختصاصی و ثبت <span dir="ltr">evidence/receipt</span> |
| <span dir="ltr">[pori_gate.py](03-software-development/tools/pori_gate.py)</span> | اجرای گیت تعریف‌شده، توقف در شکست و حفظ شواهد |
| <span dir="ltr">[ci_triage.py](03-software-development/tools/ci_triage.py)</span> | توصیهٔ آفلاین برای تشخیص و تصمیم‌گیری CI بر اساس رسید |
| <span dir="ltr">[stop_hook.py](03-software-development/tools/stop_hook.py)</span> | نمونهٔ ابزار لایهٔ Hook؛ فقط پس از تطبیق، trust و مجوز؛ غیرفعال به‌صورت پیش‌فرض |


**مثال اجرای محدود:** پس از نصب و بازبینی در پروژهٔ مقصد:

</div>

~~~powershell
python -B tools/pori-standard/pori_run.py run --joined -- python -B -c "print('synthetic smoke test')"
~~~


<div dir="rtl" lang="fa" align="right">

گزینهٔ <span dir="ltr">`--joined`</span> اعلام قرارداد انتظار برای تمام فرزندان و بسته‌شدن handleهاست، نه تضمین مستقل wrapper. آن را برای فرمان واقعی فقط پس از اعتبارسنجی adapter استفاده کنید. در شکست یا ابهام scratch حفظ می‌شود. هیچ پاک‌سازی سراسری Temp یا cache انجام نمی‌شود.

پس از تکمیل و بازبینی config واقعی گیت‌ها:

</div>

~~~powershell
python -B tools/pori-standard/pori_gate.py FAST --config .pori-standard/gates.json --approved
~~~


<div dir="rtl" lang="fa" align="right">

گیت‌های PACKAGE و FINAL به <span dir="ltr">`--milestone`</span> نیاز دارند. برای مثال‌های config، scratch اختصاصی و <span dir="ltr">CI triage</span>، ابتدا [راهنمای ابزارها](03-software-development/TOOLS.fa.md) را بخوانید.

### Local Tools v0.1 — افزونهٔ اختیاری


| Tool | کارکرد |
| --- | --- |
| <span dir="ltr">[pori_capsule.py](03-software-development/tools/pori_capsule.py)</span> | مشاهدهٔ محدود لاگ‌های runner تا ۳۲ MiB، hash و شماره خطوط تشخیصی |
| <span dir="ltr">[pori_index.py](03-software-development/tools/pori_index.py)</span> | Index محلی نمادها؛ AST برای Python و anchor متنی برای سایر زبان‌های پشتیبانی‌شده |
| <span dir="ltr">[pori_doctor.py](03-software-development/tools/pori_doctor.py)</span> | بررسی خواندنی چیدمان و وضعیت قابل مشاهدهٔ محیط و نصب |


[راهنمای v0.1](03-software-development/templates/PORI_LOCAL_TOOLS.md) شامل پیش‌نیاز، محدودیت‌ها، دستورات <span dir="ltr">inspect/expand/refresh/query/unfold</span> و روش بررسی محیط است.

### Efficiency Preview v0.2 — افزونهٔ پنج‌گانهٔ جدید


**پنج ابزار جدید در کنار نسخه‌های قبلی؛ فقط فراخوانی صریح و بدون تغییر ۶۰ بند استاندارد.**

| Package | CLI | قابلیت |
| --- | --- | --- |
| <span dir="ltr">Token Intelligence</span> | <span dir="ltr">[pori_usage.py](03-software-development/tools/pori_usage.py)</span> | خواندن Usage ثبت‌شده در JSONL، تفکیک <span dir="ltr">input/cached/output/reasoning</span> در صورت وجود و مقایسهٔ قبل/بعد |
| <span dir="ltr">Smart Gate Planner</span> | <span dir="ltr">[pori_gate_plan.py](03-software-development/tools/pori_gate_plan.py)</span> | توصیهٔ گیت از روی Snapshot بازبینی‌شده، هشدار گیت ناکافی و شناسایی تکرار درخواست |
| <span dir="ltr">Capsule v0.2</span> | <span dir="ltr">[pori_capsule_v2.py](03-software-development/tools/pori_capsule_v2.py)</span> | Streaming لاگ تا ۵۱۲ MiB، نامزدهای تشخیصی اول و آخر، پنج پروفایل تخصصی و auto |
| <span dir="ltr">Context Budget Inspector</span> | <span dir="ltr">[pori_context.py](03-software-development/tools/pori_context.py)</span> | اندازهٔ فایل‌های انتخابی، شمارش تقریبی خطوط تکراری و metadata اسکیل‌ها |
| <span dir="ltr">Index v0.2</span> | <span dir="ltr">[pori_index_v2.py](03-software-development/tools/pori_index_v2.py)</span> | فیلتر نام، مسیر و نوع نماد، صفحه‌بندی، اعتبارسنجی تازگی و سرنخ import |


[راهنمای کامل Efficiency Preview v0.2](03-software-development/templates/PORI_EFFICIENCY_PREVIEW.fa.md) · [شواهد آزمون v0.2](03-software-development/VALIDATION_EFFICIENCY_PREVIEW.md)

#### Examples | نمونهٔ فرمان‌های v0.2


دستورهای زیر برای پروژه‌ای هستند که فایل‌های استاندارد در آن نصب شده و مسیرها و داده‌های مورد نیاز قبلاً به‌صورت محلی تهیه و بازبینی شده‌اند. از ریشهٔ مخزن استاندارد، به‌جای <span dir="ltr">`tools/pori-standard/`</span> از <span dir="ltr">`03-software-development/tools/`</span> استفاده کنید. اجرای همهٔ ابزارها پشت سر هم لازم نیست.

<span dir="ltr">**1 — Token Intelligence:**</span> از یک فایل <span dir="ltr">UTF-8</span> مربوط به یک invocation از <span dir="ltr">`codex exec --json`</span> استفاده کنید. خود ابزار Codex را اجرا نمی‌کند، پوشه‌های Session را اسکن نمی‌کند و داده ارسال نمی‌کند.

</div>

~~~powershell
python -B tools/pori-standard/pori_usage.py report .pori-local/usage-before.jsonl
python -B tools/pori-standard/pori_usage.py compare .pori-local/usage-before.jsonl .pori-local/usage-after.jsonl --comparable-reviewed
~~~


<div dir="rtl" lang="fa" align="right">

مقادیر ناموجود ناشناخته‌اند؛ ورودی cacheشده زیرمجموعهٔ input و reasoning زیرمجموعهٔ output است. آن‌ها را دوباره جمع نکنید. مقایسه به هم‌ارزی شرایط و پذیرش مستقل نیاز دارد.

<span dir="ltr">**2 — Smart Gate Planner:**</span> ابتدا policy و Snapshot واقعی و بازبینی‌شده را طبق راهنما تهیه کنید. فایل‌های زیر صرفاً نمونه هستند و آمادهٔ اجرای واقعی نیستند: <span dir="ltr">[policy](03-software-development/templates/PORI_EFFICIENCY_GATE_POLICY.json.example)</span> و <span dir="ltr">[snapshot](03-software-development/templates/PORI_EFFICIENCY_GATE_SNAPSHOT.json.example)</span>.

</div>

~~~powershell
python -B tools/pori-standard/pori_gate_plan.py plan --project . --policy .pori-local/gate-policy.json --snapshot .pori-local/gate-snapshot.json --requested PACKAGE
~~~


<div dir="rtl" lang="fa" align="right">

Planner رأساً Git را اجرا یا تازگی Snapshot را احراز نمی‌کند. هیچ Build، Test، Skip یا پذیرش خودکار ندارد.

<span dir="ltr">**3 — Capsule v0.2:**</span> تنها روی <span dir="ltr">Run ID</span> معتبر و evidence واقعی Pori کار می‌کند. <span dir="ltr">RUN_ID</span> و <span dir="ltr">SHA256</span> را با مقادیر واقعی جایگزین کنید.

</div>

~~~powershell
python -B tools/pori-standard/pori_capsule_v2.py --project . --run-id RUN_ID --step 1 inspect --profile auto
python -B tools/pori-standard/pori_capsule_v2.py --project . --run-id RUN_ID --step 1 expand --sha256 SHA256 --start 20 --count 10 --reviewed-content
~~~


<div dir="rtl" lang="fa" align="right">

Inspect متن خام لاگ را نمایش نمی‌دهد. Expand تنها با بررسی قبلی مجاز بودن متن، حداکثر ۴۰ خط، ۱۰۲۴ بایت برای هر خط منتخب و سقف مشترک خروجی عمل می‌کند. پروفایل‌ها سرنخ‌اند، نه اثبات علت خطا.

<span dir="ltr">**4 — Context Budget Inspector:**</span> فایل‌های مشخص و مرتبط را بررسی کنید.

</div>

~~~powershell
python -B tools/pori-standard/pori_context.py --project . --file AGENTS.md --file CURRENT_STATE.md --reviewed-files
~~~


<div dir="rtl" lang="fa" align="right">

حداکثر ۱۶ فایل منتخب، ۶۴ KiB برای هر فایل و ۲۵۶ KiB مجموع ورودی. هیچ متن دستوری منتشر یا بازنویسی نمی‌شود. اندازهٔ بایت، شمارش واقعی توکن نیست.

<span dir="ltr">**5 — Index v0.2:**</span> ابتدا طبق راهنمای <span dir="ltr">v0.1</span>، ignore واقعی، untracked بودن store، ایجاد مجاز <span dir="ltr">`.pori-local/`</span> و محدودهٔ source را بررسی کنید. مثال src را با محدودهٔ مجاز واقعی جایگزین کنید.

</div>

~~~powershell
python -B tools/pori-standard/pori_index.py --project . refresh --scope src --approved-local-store
python -B tools/pori-standard/pori_index_v2.py --project . query --name calculate --path src --kind function --match exact --limit 8 --reviewed-scope
~~~


<div dir="rtl" lang="fa" align="right">

<span dir="ltr">Index v0.2</span> فرمت cache را تغییر نمی‌دهد و refresh خودکار ندارد. نتیجهٔ خالی اثبات نبود نماد نیست؛ <span dir="ltr">import hints</span> جایگزین graph وابستگی یا تحلیل معنایی نمی‌شوند. مسیرها و نام نمادها نیز می‌توانند محرمانه باشند.

### ابزارهای اختیاری در یک نگاه


</div>

| Feature | Behavior |
| --- | --- |
| Extra model / API / proxy / MCP | Required: no |
| Daemon / automatic invocation / forced hook | Required: no |
| Third-party Python packages | Required: no |
| Global Codex configuration | Changed automatically: no |
| v0.2 utilities | Read-only, explicit input |
| v0.1 Index refresh | Writes an approved project-local cache |
| Normal bounded JSON output of local previews | Maximum 4096 bytes; not a token budget |
| Actual Codex usage / billing / quota savings | Must be measured; not guaranteed |


---


## Project structure


~~~text
Pori-ai-Standard/
+-- README.md                       Project overview
+-- AGENTS.md                       Instructions for this reference repository
+-- CHANGELOG.md                    Recorded changes
+-- VERSION                         Core version
+-- LICENSE / NOTICE / SUPPORT.md   Rights, attribution and support
+-- 03-software-development/
    +-- STANDARD.fa.md              60 rules
    +-- TRACEABILITY.md             Rule coverage
    +-- START_NEW_PROJECT.fa.md     New-project adoption
    +-- ADOPT_EXISTING_PROJECT.fa.md Existing-project adoption
    +-- CI_CD_STANDARD.fa.md        CI/CD policy
    +-- TOOLS.fa.md                 Tool instructions
    +-- VALIDATION*.md              Evidence and limitations
    +-- .agents/skills/             5 skills, references and memory scripts
    +-- templates/                  Project documents and optional guides
    +-- tools/                      Python CLIs
    +-- tests/                      Synthetic regression suites
    +-- examples/                   Inactive samples and measurement plan
    +-- prompts/                    Task and resume templates
    +-- schemas/                    Evidence and metric contracts
~~~


<div dir="rtl" lang="fa" align="right">

### الگوهای مهم پروژهٔ مقصد


| گروه | فایل‌های مهم |
| --- | --- |
| تعریف پروژه | <span dir="ltr">[PROJECT_BRIEF](03-software-development/templates/PROJECT_BRIEF.md)</span>، <span dir="ltr">[ARCHITECTURE](03-software-development/templates/ARCHITECTURE.md)</span>، <span dir="ltr">[DECISIONS](03-software-development/templates/DECISIONS.md)</span>، <span dir="ltr">[ROADMAP](03-software-development/templates/ROADMAP.md)</span> |
| Context و ادامهٔ کار | <span dir="ltr">[AGENTS](03-software-development/templates/AGENTS.md)</span>، <span dir="ltr">[CURRENT_STATE](03-software-development/templates/CURRENT_STATE.md)</span>، <span dir="ltr">[RUN_STATE](03-software-development/templates/RUN_STATE.md)</span> |
| کیفیت و انتشار | <span dir="ltr">[TEST_GATES](03-software-development/templates/TEST_GATES.md)</span>، <span dir="ltr">[ACCEPTANCE](03-software-development/templates/ACCEPTANCE.md)</span>، <span dir="ltr">[RELEASE_CHECKLIST](03-software-development/templates/RELEASE_CHECKLIST.md)</span> |
| امنیت و وابستگی | <span dir="ltr">[SECURITY](03-software-development/templates/SECURITY.md)</span>، <span dir="ltr">[DEPENDENCIES](03-software-development/templates/DEPENDENCIES.md)</span>، <span dir="ltr">[PLUGIN_REVIEW](03-software-development/templates/PLUGIN_REVIEW.md)</span> |
| گزارش و شواهد | <span dir="ltr">[BUILD_RECEIPT](03-software-development/templates/BUILD_RECEIPT.md)</span>، <span dir="ltr">[TASK_REPORT](03-software-development/templates/TASK_REPORT.md)</span>، <span dir="ltr">[metrics.csv](03-software-development/templates/metrics.csv)</span> |
| CI/CD | [CI_POLICY](03-software-development/templates/CI_POLICY.md)، [CI_FAILURE_REPORT](03-software-development/templates/CI_FAILURE_REPORT.md)، [ci-metrics.csv](03-software-development/templates/ci-metrics.csv) |


<span dir="ltr">CURRENT_STATE</span> وضعیت پایدار و مختصر پروژه است؛ <span dir="ltr">RUN_STATE</span> زنده در <span dir="ltr">`.pori-local/RUN_STATE.md`</span> به Checkpoint اجرای جاری اختصاص دارد. تاریخچهٔ بلندمدت در Git و CHANGELOG بماند، نه در Context ثابت عامل.

[همهٔ الگوها](03-software-development/templates/) · [پروفایل‌های نمونه](03-software-development/examples/profiles/) · [نمونه‌های غیرفعال CI](03-software-development/examples/ci/) · [نمونه‌های غیرفعال Codex](03-software-development/examples/codex/) · [Schemaها](03-software-development/schemas/)

</div>

---


## Resource measurement


<div dir="rtl" lang="fa" align="right">

### روش اثبات کاهش مصرف توکن و هزینه


صرفه‌جویی در بایت، کاهش فضای Temp، کاهش زمان runner و کاهش مصرف توکن شاخص‌های متفاوتی هستند. هیچ‌کدام به‌تنهایی اثبات کاهش سهمیه یا هزینهٔ اشتراک Codex نیستند.

برای یک پایلوت معتبر، سه کار قابل قیاس (اصلاح کوچک، تغییر ماژول، نقطهٔ عطف) انتخاب کنید. در آزمایش بدون و با Pori، مدل، effort، نسخهٔ سورس، محیط، Context اولیه و معیار پذیرش را ثابت نگه دارید. تکرار کافی و هزینهٔ آماده‌سازی/نگهداری نیز لحاظ شود.

| Metric | شیوهٔ ثبت |
| --- | --- |
| Input / <span dir="ltr">cached input</span> / output / reasoning | از Usage واقعی قابل دسترس؛ اجزای زیرمجموعه دوباره جمع نشوند |
| <span dir="ltr">Tool calls</span> / build / retry / compaction | از شواهد قابل مشاهده؛ در نبود داده unknown |
| <span dir="ltr">Elapsed time</span> / disk / scratch | رسید اجرای واقعی؛ مستقل از مصرف توکن |
| Acceptance / <span dir="ltr">test failures</span> / skips | معیار یکسان و شاهد مستقل |
| <span dir="ltr">API cost</span> / <span dir="ltr">subscription quota</span> | دادهٔ جداگانهٔ معتبر، در صورت دسترس؛ نه تخمین از دیسک یا تعداد خطوط |


فرمول کاهش هر شاخص قابل قیاس: <span dir="ltr">`(before - after) / before * 100`</span>، مشروط بر مثبت بودن before. این فرمول جای آزمایش واقعی را نمی‌گیرد و نتیجهٔ کم‌هزینه‌تر با پذیرش ناموفق، موفقیت محسوب نمی‌شود.

[طرح سنجش قبل/بعد](03-software-development/examples/measurement-plan.fa.md) · [نمونهٔ دادهٔ سنجش](03-software-development/examples/metrics.example.json) · [قرارداد سنجه‌ها](03-software-development/schemas/metrics.schema.json)

</div>

---


## Security and privacy


Pori's optional analysis utilities are intended to run locally without additional AI models, independent network requests or external package dependencies. The execution environment and any content passed to an external coding agent remain separate trust boundaries.

<div dir="rtl" lang="fa" align="right">

- اجرای محلی یعنی ابزار در Python همان دستگاه یا محیط انتخاب‌شده اجرا شود؛ <span dir="ltr">Cloud Runner</span> به معنی اجرای روی رایانهٔ شخصی نیست.
- دفاع audit در CLIهای محلی علیه رویدادهای <span dir="ltr">socket/process</span> و برخی مسیرهای اجرای کد، sandbox سیستم‌عامل یا تضمین علیه مفسر آلوده، فایل‌سیستم خصمانه، race یا mount شبکه‌ای نیست.
- runner پایه فرمان‌های بازبینی‌شدهٔ پروژه را اجرا می‌کند. رفتار شبکه و پردازش فرزند آن فرمان‌ها مستقل از محدودیت ابزارهای تحلیلی است.
- خروجی ابزار، مسیرها، نام نمادها و لاگ‌ها ممکن است دادهٔ حساس باشند. اگر خروجی به Codex ابری داده شود، ممکن است وارد Context مدل شود؛ فقط اطلاعات بازبینی و مجازشده را ارائه کنید.
- گزینه‌های <span dir="ltr">`--reviewed-content`</span> و <span dir="ltr">`--reviewed-files`</span> اعلام بازبینی اپراتورند؛ پاک‌ساز خودکار رازها یا مجوز امنیتی نیستند.
- <span dir="ltr">`.pori-local/`</span>، شواهد خام، history، دادهٔ واقعی، توکن‌ها، credential، source خصوصی و cache پروژه را در Git عمومی ثبت نکنید.
- پاک‌سازی فقط برای scratch متعلق به همان اجرا پس از کنترل مالکیت، توقف فرایندها و حفظ artifact لازم است. در شکست، قفل، لینک، لغو یا ابهام داده حفظ شود.
- هیچ ابزار اختیاری مجوز تست حساس، پذیرش مستقل، ادغام، انتشار یا عملیات مخرب ایجاد نمی‌کند.

[راهنمای امنیت ابزارهای محلی](03-software-development/templates/PORI_LOCAL_TOOLS.md) · [محدودیت‌های v0.2](03-software-development/templates/PORI_EFFICIENCY_PREVIEW.fa.md) · [الگوی امنیت پروژه](03-software-development/templates/SECURITY.md)

</div>

---


## Validation


<div dir="rtl" lang="fa" align="right">

### Recorded evidence | شواهد ثبت‌شده


</div>

| Suite | Recorded result | Scope |
| --- | --- | --- |
| Core v1.0 | 16/16 | Historical isolated Linux tests |
| CI Triage | 8/8 | Isolated Linux tests, v1.1.0-rc.1 |
| Adaptive Memory v1.0 | 22/22 | Recorded isolated synthetic tests |
| Local Tools v0.1 | 20/20 | Isolated Linux/Python 3.13.5, 7.717 s |
| Efficiency Preview v0.2 | 28/28 | Historical isolated run; also passed in the 1.2 candidate recheck |
| Evidence-driven 1.2 + v0.2 | 57/57 | Reconstructed Linux/Python 3.13.5 subset: 29 new + 28 regression; no real Codex calls, not the full checkout suite |


<div dir="rtl" lang="fa" align="right">

این جدول بازتاب شواهد ثبت‌شده در مستندات است. نتایج ردیف‌ها را با هم به‌عنوان یک اجرای کامل و موفق روی HEAD فعلی جمع نکنید. آزمون ابزار قطعی جای ارزیابی رفتار عامل، آزمون Windows یا بنچمارک توکن واقعی را نمی‌گیرد.

</div>

[VALIDATION.md](03-software-development/VALIDATION.md) · [VALIDATION_EFFICIENCY_PREVIEW.md](03-software-development/VALIDATION_EFFICIENCY_PREVIEW.md) · [VALIDATION_EVIDENCE_PREVIEW.md](03-software-development/VALIDATION_EVIDENCE_PREVIEW.md)

### Reproduce tests


<div dir="rtl" lang="fa" align="right">

از ریشهٔ مخزن استاندارد، در Checkout جداگانه و با دادهٔ ساختگی:

</div>

~~~powershell
python -B -m unittest discover -s 03-software-development/tests -v
python -B -m unittest discover -s 03-software-development/.agents/skills/pori-adaptive-memory/tests -v
~~~


<div dir="rtl" lang="fa" align="right">

برای اجرای مستقل افزونه‌ها:

</div>

~~~powershell
python -B -m unittest discover -s 03-software-development/tests -p test_pori_optional_local.py -v
python -B -m unittest discover -s 03-software-development/tests -p test_pori_efficiency_preview.py -v
~~~


<div dir="rtl" lang="fa" align="right">

در پروژهٔ نصب‌شده، آزمون ابزارها در <span dir="ltr">`tools/pori-standard/tests/`</span> قرار دارد. نتیجهٔ جدید، نسخهٔ Python، سیستم‌عامل، SHA، scope و موارد <span dir="ltr">skip/fail</span> را ثبت کنید.

### Remaining validation | اعتبارسنجی باقی‌مانده


- [ ] اجرای یکپارچهٔ مجموعهٔ کامل آزمون‌های موجود روی نسخهٔ مورد پذیرش.
- [ ] آزمون واقعی <span dir="ltr">Windows 10</span>، NTFS، <span dir="ltr">junction/reparse</span>، قفل فایل، لغو و پایان فرایندهای فرزند.
- [ ] سازگاری ثبت Usage با نسخهٔ واقعی <span dir="ltr">Codex CLI</span> در محیط مقصد.
- [ ] بنچمارک تکرارشوندهٔ مصرف توکن همراه با معیار پذیرش یکسان.
- [ ] بازبینی مستقل امنیت، مجوزها و در صورت نیاز ایزوله‌سازی شبکه در سطح OS.
- [ ] پذیرش انسانی پروژهٔ مقصد و گیت‌های لازم پیش از انتشار.

وجود این چک‌لیست به معنی اجرای کار در پس‌زمینه یا تضمین انتشار نیست.

</div>

---


## FAQ


<div dir="rtl" lang="fa" align="right">

**آیا Pori مدل هوش مصنوعی جدید است؟** خیر. استاندارد، اسکیل و ابزار کمکی است. Codex یا عامل انتخاب‌شده به‌صورت مستقل کار می‌کند.

**آیا با اشتراک Codex می‌توان استفاده کرد؟** ابزارهای محلی اختیاری به API اضافی نیاز ندارند؛ قابلیت اجرای فرمان و دسترسی عامل به ابزارها به محیط و نسخهٔ نصب‌شده بستگی دارد. Pori دسترسی اشتراک یا محدودیت آن را تغییر نمی‌دهد.

**آیا باید هر بار تمام اسکیل‌ها را بخوانم؟** خیر. فقط metadata و فایل مرتبط طبق رفتار عامل و نیاز واقعی؛ README کامل نباید دستور دائمی Task باشد.

**آیا Gate Planner از اجرای تست تکراری جلوگیری قطعی می‌کند؟** خیر. درخواست تکراری را از روی دادهٔ بازبینی‌شده نشان می‌دهد؛ تصمیم و اجرای گیت مستقل‌اند. هیچ تست یا کنترل لازم را خودکار Skip نمی‌کند.

**آیا Index یا Capsule اطلاعات را فشرده یا خلاصهٔ معنایی می‌کنند؟** ابزارهای قطعی برای انتخاب محدود سرنخ‌ها و بازیابی متن مجازند؛ مدل معنایی اضافی ندارند و جای اصل شاهد را نمی‌گیرند.

**آیا درصد کاهش مصرف توکن مشخص است؟** هنوز خیر. شواهد فعلی، تست‌های قطعی ابزارند؛ درصد معتبر به بنچمارک واقعی قبل/بعد نیاز دارد.

**آیا نصب استاندارد به پروژهٔ موجود آسیب می‌زند؟** Bootstrap فقط فایل‌های مفقود را کپی می‌کند، ولی پذیرش و ادغام AGENTS، ignore و گیت‌ها نیازمند بازبینی دستی است. ابتدا <span dir="ltr">dry-run</span> روی Checkout جداگانه انجام دهید.

**آیا Windows پشتیبانی قطعی دارد؟** ابزارها برای <span dir="ltr">Windows/Linux</span> طراحی شده‌اند؛ اعتبارسنجی عملی Windows هنوز لازم است. پیش از استفادهٔ واقعی، آزمون‌های محیط مقصد انجام شوند.

</div>

---


## Documentation


<div dir="rtl" lang="fa" align="right">

| موضوع | مرجع |
| --- | --- |
| ورودی اصلی استاندارد | <span dir="ltr">[Development README](03-software-development/README.md)</span> |
| قوانین و پوشش | <span dir="ltr">[STANDARD.fa.md](03-software-development/STANDARD.fa.md)</span> / <span dir="ltr">[TRACEABILITY.md](03-software-development/TRACEABILITY.md)</span> |
| شروع، پذیرش و ارتقا | <span dir="ltr">[New project](03-software-development/START_NEW_PROJECT.fa.md)</span> / <span dir="ltr">[Existing project](03-software-development/ADOPT_EXISTING_PROJECT.fa.md)</span> / <span dir="ltr">[Upgrade](03-software-development/UPGRADE_FROM_1.0.fa.md)</span> |
| Build, Test, CI/CD | [Tools](03-software-development/TOOLS.fa.md) / [CI/CD Standard](03-software-development/CI_CD_STANDARD.fa.md) |
| Adaptive Memory | [Guide](03-software-development/.agents/skills/pori-adaptive-memory/README.fa.md) |
| Local v0.1 / Efficiency v0.2 | [Local Tools](03-software-development/templates/PORI_LOCAL_TOOLS.md) / [Efficiency Preview](03-software-development/templates/PORI_EFFICIENCY_PREVIEW.fa.md) |
| آزمون و محدودیت‌ها | <span dir="ltr">[Validation](03-software-development/VALIDATION.md)</span> / <span dir="ltr">[v0.2 validation](03-software-development/VALIDATION_EFFICIENCY_PREVIEW.md)</span> |
| منابع طراحی و اطلاعات نسخه | <span dir="ltr">[SOURCES.md](03-software-development/SOURCES.md)</span> / <span dir="ltr">[CHANGELOG.md](CHANGELOG.md)</span> / <span dir="ltr">[VERSION](VERSION)</span> |


</div>

## Contributing


Contributions are welcome through issues and reviewed pull requests. Start with a clear problem statement and a reproducible synthetic example; identify the affected rule or tool, preserve existing evidence and document any trade-offs.

<div dir="rtl" lang="fa" align="right">

- برای تغییر کد، تست رگرسیون متناسب و شواهد واقعی ارائه کنید.
- قابلیت‌های اختیاری را بدون نیاز روشن و بازبینی به مسیر اجباری عامل اضافه نکنید.
- هیچ وابستگی خارجی، فراخوانی مدل اضافی، ارسال خودکار داده یا تغییر سراسری تنظیمات بدون بررسی و مجوز اضافه نکنید.
- از انتشار دادهٔ محرمانه یا log واقعی خودداری کنید؛ نمونهٔ ساختگی کافی است.
- تغییرات، مجوز و انتساب را حفظ کنید؛ ادعای نتیجهٔ آزمون یا صرفه‌جویی بدون شاهد نکنید.

</div>

[Issue tracker](https://github.com/mehdiporbaba/Pori-ai-Standard/issues) · [Pull requests](https://github.com/mehdiporbaba/Pori-ai-Standard/pulls) · [Repository guidance](AGENTS.md)

## Support


**Mehdi Porbaba — Pori AI Standard**

<div dir="rtl" lang="fa" align="right">

- <span dir="ltr">Official website</span> / وب‌سایت رسمی: <span dir="ltr">[baranai.ir](https://baranai.ir)</span>
- Telegram / تلگرام: <span dir="ltr">[@porbaba](https://t.me/porbaba)</span>
- Source and issue tracker: [mehdiporbaba/Pori-ai-Standard](https://github.com/mehdiporbaba/Pori-ai-Standard)
- [Support guidelines](SUPPORT.md)

</div>

When reporting a problem, include only a sanitized description, relevant version, and reproducible synthetic example. Do not send credentials, private source, personal data or raw production logs. These are optional contact channels; the tools do not contact them automatically.

## License


The original development standard, skills, tools, templates and accompanying documentation in this licensed snapshot are available under the [Apache License, Version 2.0](LICENSE). See [NOTICE](NOTICE) for the applicable copyright, attribution, and scope.

You may fork, use, modify, and redistribute the covered material, including for commercial purposes, under the terms of the license. Preserve the required notices, provide the license, and mark modified files as required by section 4. The upstream project and creator are **Pori AI Standard — Mehdi Porbaba (@mehdiporbaba)**. A different repository name is permitted; do not imply endorsement or use trademarks beyond the license's terms.

<div dir="rtl" lang="fa" align="right">

استفاده، Fork، تغییر و بازتوزیع بخش‌های مشمول مجوز، حتی برای کاربرد تجاری، مطابق <span dir="ltr">Apache 2.0</span> مجاز است. هنگام بازتوزیع، اعلامیه‌های لازم حق مؤلف و انتساب، متن مجوز و اعلام تغییرات را طبق بند ۴ حفظ کنید. نام و نشانی پروژه اصلی در NOTICE ثبت شده است.

این مجوز به آثار خارج از دامنه اعلام‌شده، دارایی‌های ثالث، علائم تجاری و مواد دارای حقوق مستقل تسری ندارد. مجوز فقط برای محتوای توسعهٔ اصیل این snapshot و مستندات همراه آن است. در صورت انتقال الگوها یا ابزارها به پروژه دیگر، NOTICE و LICENSE مربوط به فایل‌های اقتباس‌شده را حفظ کنید؛ مجوز کد مستقل پروژه مقصد تغییر نمی‌کند.

</div>

---


**Pori AI Standard — My Choice Your Goals**

*Reduce unnecessary work. Preserve evidence. Build with accountability.*
