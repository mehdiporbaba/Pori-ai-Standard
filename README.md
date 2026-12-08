# Pori AI Standard

**My Choice Your Goals**

**An evidence-driven engineering standard for efficient AI-assisted software development.**

استاندارد مستقل مهندسی نرم‌افزار برای توسعهٔ پروژه‌ها با عامل‌های هوش مصنوعی، مدیریت Context و مصرف منابع، جلوگیری از دوباره‌کاری و حفظ کیفیت، امنیت و قابلیت ردیابی.

> Created and maintained by **[Mehdi Porbaba (@mehdiporbaba)](https://github.com/mehdiporbaba)**.
>
> **Core:** 1.1.0-rc.1 · **Optional extensions:** Adaptive Memory v1.0, Local Tools v0.1, Efficiency Preview v0.2, Evidence-driven Optimization 1.2 review preview · **Python:** 3.11+ · **License:** [Apache-2.0](LICENSE) / [NOTICE](NOTICE)

[English overview](#english-overview) · [راهنمای فارسی](#persian-guide) · [Quick start](#quick-start) · [Tools](#tools) · [Validation](#validation) · [Support](#support) · [License](#license)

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

### ۱. فلسفه و هدف پروژه

Pori AI Standard برای تیم‌ها و توسعه‌دهندگانی طراحی شده است که می‌خواهند از عامل‌های برنامه‌نویسی مانند Codex در پروژه‌های واقعی استفاده کنند، اما با مشکلاتی نظیر افزایش Context، مصرف نامشخص توکن، Build و Test تکراری، انباشت فایل موقت، گم‌شدن وضعیت کار و تکرار خطاهای قبلی روبه‌رو هستند.

اصل طراحی این است: **کار قطعی را به ابزار قطعی بسپار؛ فقط اطلاعات مرتبط را به مدل ارائه کن؛ صحت نتیجه را مستقل از هزینهٔ اجرا اثبات کن.**

این استاندارد در پروژه‌های کوچک، پروژه‌های چندماژولی، نرم‌افزار دسکتاپ، وب و جریان‌های توسعهٔ طولانی قابل تطبیق است. نمونه‌هایی برای Python/SQLite، Node/Electron، .NET و PHP/WordPress ارائه شده‌اند؛ این نمونه‌ها به معنی تأیید عملیاتی همهٔ فناوری‌ها نیستند.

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

نسخه‌های جدید Capsule و Index در کنار نسخه‌های قبلی قرار دارند. Index v0.2 از Cache نسخهٔ قبلی استفاده می‌کند. ابزارهای جدید و راهنمای آن‌ها در هر Task یا SessionStart به‌صورت اجباری اجرا یا خوانده نمی‌شوند.

### ۳. استاندارد ۶۰ بندی توسعه

[متن کامل استاندارد](03-software-development/STANDARD.fa.md) مرجع الزامات است. جدول زیر فقط نقشهٔ مطالعهٔ گزینشی آن است، نه جایگزین قواعد:

| بخش | بندها | محور |
| --- | --- | --- |
| A | 01–05 | شروع یا پذیرش پروژه، بررسی وضعیت واقعی و جلوگیری از بازنویسی کار موجود |
| B | 06–10 | گیت‌های Build/Test و جلوگیری از اجرای سنگین غیرضروری |
| C | 11–24 | فضای دیسک، Temp، مالکیت scratch و حفظ شواهد |
| D | 25–38 | Context، توکن، Checkpoint، Resume، caching و reasoning متناسب با ریسک |
| E | 39–43 | اسکیل‌ها، ابزارهای قطعی، ارزیابی وابستگی و حفاظت اطلاعات |
| F | 44–48 | سنجش قبل/بعد، ثبت نتیجه و ادامهٔ رودمپ |
| G | 49–60 | CI/CD، تریگرها، Retry، provenance، concurrency و معیار پذیرش |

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

برخلاف اجرای مستقیم گیت، Smart Gate Planner فقط توصیهٔ قابل بازبینی ارائه می‌دهد. تشخیص درخواست تکراری به معنی اثبات اجرای موفق پیشین نیست.

### ۵. اسکیل‌های تخصصی

اسکیل‌ها در مسیر `.agents/skills/` پروژهٔ پذیرنده قرار می‌گیرند. فقط اسکیل مرتبط با کار انتخاب شود؛ metadata اسکیل‌ها ممکن است در عامل میزبان سربار اولیه ایجاد کند، اما متن کامل همهٔ اسکیل‌ها نباید بی‌دلیل بارگذاری شود.

| Skill | کاربرد و زمان استفاده |
| --- | --- |
| [pori-efficient-development](03-software-development/.agents/skills/pori-efficient-development/SKILL.md) | برنامه‌ریزی و پیاده‌سازی تغییر کد، انتخاب تست متناسب و جلوگیری از Build تکراری |
| [pori-task-cleanup](03-software-development/.agents/skills/pori-task-cleanup/SKILL.md) | کارهایی که فایل موقت تولید می‌کنند؛ حفظ artifact و پاک‌سازی اجرای متعلق به پروژه |
| [pori-context-handoff](03-software-development/.agents/skills/pori-context-handoff/SKILL.md) | Task طولانی، Compaction یا Resume؛ ادامه از وضعیت و شواهد معتبر |
| [pori-ci-triage](03-software-development/.agents/skills/pori-ci-triage/SKILL.md) | شکست CI، تغییر چرخهٔ اجرا یا تصمیم دربارهٔ Retry |
| [pori-adaptive-memory](03-software-development/.agents/skills/pori-adaptive-memory/SKILL.md) | Recall، ثبت تجربهٔ تأییدشدهٔ پرهزینه یا Distillation؛ نه برای گزارش روتین هر Task |

### ۶. حافظهٔ تطبیقی مهندسی v1.0

هدف حافظهٔ تطبیقی، تبدیل تجربهٔ ارزشمند به کنترل مهندسی قابل استفادهٔ مجدد است، نه ثبت همهٔ گفتگوها یا افزایش نامحدود حافظه.

- **Recall:** جست‌وجوی دقیق بر اساس علامت خطا یا مسیر مرتبط، با حداکثر سه یادداشت و ۳ KiB خروجی.
- **Learn:** ثبت گزینشی علت احرازشده؛ تست رگرسیون، assertion و guard بر افزودن متن تکراری اولویت دارند.
- **Distill:** ادغام بازبینی‌شدهٔ قواعد هم‌خانواده با حفظ علت، استثناها، شناسه و شواهد؛ بدون حذف خودکار.
- بودجهٔ طراحی: ۳۲ رکورد فعال، آستانهٔ بازبینی ۲۴، Index حداکثر ۱۶ KiB و هر یادداشت حداکثر ۱۲۰۰ بایت.

کار موفق معمولی، تایپوی یک‌باره و خلاصهٔ عادی نشست نیاز به ثبت حافظه ندارند. حافظه نباید کنترل‌های الزامی پروژه را جایگزین کند.

[راهنمای کامل حافظهٔ تطبیقی](03-software-development/.agents/skills/pori-adaptive-memory/README.fa.md) · [ارزیابی اختیاری رفتار و مصرف واقعی](03-software-development/.agents/skills/pori-adaptive-memory/references/eval.md)

---

## Evidence-driven Optimization 1.2 — review preview

- **Measurement first:** opt-in `pori_capture.py` captures a single explicitly authorized existing Codex CLI invocation; `pori_evidence.py` parses local JSONL, reports acceptance, incomplete runs and paired task statistics. No hidden or extra model call.
- **Stable context:** root/template AGENTS each under 1024 bytes in the candidate; changing state is separate. Prior controls remain in the on-demand policy. Provider caching and rendered-context tokens are not controlled by Pori.
- **Mechanical priorities:** Capsule, verified handoff, bounded hash-aware reads; pinned policy reduces repeat approval only for the exact previously reviewed content. Index, Gate Planner, Adaptive Memory and Doctor remain optional experiments; native tools first for simple work.
- **Evidence gate:** at least 20 distinct comparable tasks, two AB/BA paired repetitions per task, all acceptance checks passed and one measurement stratum; real setup and extra maintenance costs needed for a break-even estimate. A small or incomplete pilot is only a case study. No actual paired Codex pilot has been executed.

[راهنمای اجرایی فارسی](03-software-development/templates/PORI_EVIDENCE_PREVIEW.fa.md) · [قواعد کامل کاربردی](03-software-development/templates/PORI_ENGINEERING_POLICY.md) · [شواهد و محدودیت‌ها](03-software-development/VALIDATION_EVIDENCE_PREVIEW.md)

ابزارها فقط با انتخاب صریح کاربر اجرا می‌شوند. گیت Context محلی و اختیاری است؛ CI، Hook، مدل یا API اضافی فعال نشده است. Wrapper اجرای Codex موجود را ثبت می‌کند و رفتار شبکه‌ای معمول Codex تابع محیط خودش است. هیچ ادعای کاهش هزینه یا توکن واقعی نداریم. این نسخه نیازمند بازبینی مستقل است.

---

## Quick start

### Prerequisites | پیش‌نیازها

- Git و Python 3.11+ از منبع مورد اعتماد.
- یک Checkout جداگانه از استاندارد و یک Checkout مستقل از پروژهٔ مقصد.
- امکان بازبینی فایل‌های موجود، مجوز دسترسی محلی و فضای کافی برای scratch/evidence.
- آشنایی با فرمان‌های واقعی Build/Test پروژه. برای استفاده از Codex، نصب و دسترسی معتبر آن جداگانه لازم است؛ Pori آن را نصب یا پیکربندی سراسری نمی‌کند.

Python utilities use the standard library. The project-specific build/test commands may have their own dependencies and network behavior; the Pori runner is not an OS sandbox.

### 1. Clone the preview branch

فرمان‌های زیر به همین شاخهٔ پیش‌نمایش اشاره دارند؛ برای استفادهٔ قابل تکرار در پروژه، پس از بازبینی commit دقیق را ثبت کنید. دریافت مخزن از GitHub به شبکه نیاز دارد، اما ابزارهای تحلیلی اختیاری پس از دریافت برای اجرای محلی طراحی شده‌اند.

~~~powershell
git clone --branch feature/pori-evidence-v12 https://github.com/mehdiporbaba/Pori-ai-Standard.git
cd Pori-ai-Standard
git rev-parse HEAD
python --version
~~~

### 2. Choose an adoption path

| پروژه | راهنمای لازم |
| --- | --- |
| پروژهٔ جدید | [START_NEW_PROJECT.fa.md](03-software-development/START_NEW_PROJECT.fa.md) |
| پروژهٔ موجود | [ADOPT_EXISTING_PROJECT.fa.md](03-software-development/ADOPT_EXISTING_PROJECT.fa.md) |
| ارتقا از 1.0 | [UPGRADE_FROM_1.0.fa.md](03-software-development/UPGRADE_FROM_1.0.fa.md) |

پروژهٔ موجود را با AUDIT_ONLY آغاز کنید: HEAD، شاخه، PR مرتبط، تغییرات local، AGENTS قبلی، ابزارها، وابستگی‌ها، گیت‌ها و شواهد موجود را بررسی کنید. از تغییرات ثبت‌نشده محافظت کنید.

### 3. Preview installation (dry run)

از ریشهٔ مخزن استاندارد، مسیر نمونه را با مسیر واقعی پروژهٔ جداگانه جایگزین کنید. هر فرمان PowerShell یک خط مستقل است.

~~~powershell
python -B 03-software-development/tools/bootstrap.py --project "D:/MyProject"
~~~

این فرمان فقط فهرست فایل‌هایی را که باید نگه داشته یا کپی شوند نمایش می‌دهد. پس از بررسی diff و احراز مجوز:

~~~powershell
python -B 03-software-development/tools/bootstrap.py --project "D:/MyProject" --apply
~~~

Bootstrap فقط فایل‌های مفقود را اضافه می‌کند؛ فایل موجود را overwrite یا حذف نمی‌کند و ابزار اختیاری، CI، Hook یا تنظیمات سراسری Codex را فعال نمی‌کند.

**پس از انتقال:** فایل‌های AGENTS و gitignore موجود را دستی تطبیق دهید؛ `.pori-standard/.gitignore.example` را بررسی کنید؛ فرمان‌های واقعی گیت‌ها را تنظیم کنید؛ و پیش از استفاده از scratch یا cache، تأیید کنید که `.pori-local/` واقعاً ignore شده و فایل tracked در آن وجود ندارد.

~~~powershell
git -C "D:/MyProject" check-ignore -v -- .pori-local/code-index.json
git -C "D:/MyProject" ls-files -- .pori-local
~~~

فرمان دوم باید خالی باشد. صرف وجود یک rule در فایل gitignore به معنی بررسی واقعی Git نیست.

### 4. Validate before real use

از ریشهٔ مخزن استاندارد، مجموعهٔ ابزارهای v0.2 را روی fixture ساختگی امتحان کنید:

~~~powershell
python -B -m unittest discover -s 03-software-development/tests -p test_pori_efficiency_preview.py -v
~~~

پس از بررسی سایر آزمون‌ها در بخش [Validation](#validation)، در پروژهٔ پذیرنده یک اجرای آزمایشی محدود با adapter بازبینی‌شده انجام دهید. قبل از استفادهٔ عملی Windows، رفتار فایل‌سیستم، فرایندهای فرزند، قفل فایل و junction/reparse را احراز کنید.

### 5. Start or resume a task

از [TASK.fa.md](03-software-development/prompts/TASK.fa.md) و [RESUME.fa.md](03-software-development/prompts/RESUME.fa.md) به‌عنوان الگوی اختیاری استفاده کنید. در کار طولانی، وضعیت جاری و NEXT را ثبت کنید، با HEAD/diff و شواهد تطبیق دهید و سپس ادامه دهید. تمام این README را داخل AGENTS یا Prompt دائمی کپی نکنید.

---

## Tools

### ابزارهای اجرایی پایه (Core)

| Tool | وظیفه |
| --- | --- |
| [bootstrap.py](03-software-development/tools/bootstrap.py) | نصب dry-run و copy-missing-only |
| [pori_run.py](03-software-development/tools/pori_run.py) | اجرای فرمان بازبینی‌شده، scratch اختصاصی و ثبت evidence/receipt |
| [pori_gate.py](03-software-development/tools/pori_gate.py) | اجرای گیت تعریف‌شده، توقف در شکست و حفظ شواهد |
| [ci_triage.py](03-software-development/tools/ci_triage.py) | توصیهٔ آفلاین برای تشخیص و تصمیم‌گیری CI بر اساس رسید |
| [stop_hook.py](03-software-development/tools/stop_hook.py) | نمونهٔ ابزار لایهٔ Hook؛ فقط پس از تطبیق، trust و مجوز؛ غیرفعال به‌صورت پیش‌فرض |

**مثال اجرای محدود:** پس از نصب و بازبینی در پروژهٔ مقصد:

~~~powershell
python -B tools/pori-standard/pori_run.py run --joined -- python -B -c "print('synthetic smoke test')"
~~~

گزینهٔ `--joined` اعلام قرارداد انتظار برای تمام فرزندان و بسته‌شدن handleهاست، نه تضمین مستقل wrapper. آن را برای فرمان واقعی فقط پس از اعتبارسنجی adapter استفاده کنید. در شکست یا ابهام scratch حفظ می‌شود. هیچ پاک‌سازی سراسری Temp یا cache انجام نمی‌شود.

پس از تکمیل و بازبینی config واقعی گیت‌ها:

~~~powershell
python -B tools/pori-standard/pori_gate.py FAST --config .pori-standard/gates.json --approved
~~~

گیت‌های PACKAGE و FINAL به `--milestone` نیاز دارند. برای مثال‌های config، scratch اختصاصی و CI triage، ابتدا [راهنمای ابزارها](03-software-development/TOOLS.fa.md) را بخوانید.

### Local Tools v0.1 — افزونهٔ اختیاری

| Tool | کارکرد |
| --- | --- |
| [pori_capsule.py](03-software-development/tools/pori_capsule.py) | مشاهدهٔ محدود لاگ‌های runner تا ۳۲ MiB، hash و شماره خطوط تشخیصی |
| [pori_index.py](03-software-development/tools/pori_index.py) | Index محلی نمادها؛ AST برای Python و anchor متنی برای سایر زبان‌های پشتیبانی‌شده |
| [pori_doctor.py](03-software-development/tools/pori_doctor.py) | بررسی خواندنی چیدمان و وضعیت قابل مشاهدهٔ محیط و نصب |

[راهنمای v0.1](03-software-development/templates/PORI_LOCAL_TOOLS.md) شامل پیش‌نیاز، محدودیت‌ها، دستورات inspect/expand/refresh/query/unfold و روش بررسی محیط است.

### Efficiency Preview v0.2 — افزونهٔ پنج‌گانهٔ جدید

**پنج ابزار جدید در کنار نسخه‌های قبلی؛ فقط فراخوانی صریح و بدون تغییر ۶۰ بند استاندارد.**

| Package | CLI | قابلیت |
| --- | --- | --- |
| Token Intelligence | [pori_usage.py](03-software-development/tools/pori_usage.py) | خواندن Usage ثبت‌شده در JSONL، تفکیک input/cached/output/reasoning در صورت وجود و مقایسهٔ قبل/بعد |
| Smart Gate Planner | [pori_gate_plan.py](03-software-development/tools/pori_gate_plan.py) | توصیهٔ گیت از روی Snapshot بازبینی‌شده، هشدار گیت ناکافی و شناسایی تکرار درخواست |
| Capsule v0.2 | [pori_capsule_v2.py](03-software-development/tools/pori_capsule_v2.py) | Streaming لاگ تا ۵۱۲ MiB، نامزدهای تشخیصی اول و آخر، پنج پروفایل تخصصی و auto |
| Context Budget Inspector | [pori_context.py](03-software-development/tools/pori_context.py) | اندازهٔ فایل‌های انتخابی، شمارش تقریبی خطوط تکراری و metadata اسکیل‌ها |
| Index v0.2 | [pori_index_v2.py](03-software-development/tools/pori_index_v2.py) | فیلتر نام، مسیر و نوع نماد، صفحه‌بندی، اعتبارسنجی تازگی و سرنخ import |

[راهنمای کامل Efficiency Preview v0.2](03-software-development/templates/PORI_EFFICIENCY_PREVIEW.fa.md) · [شواهد آزمون v0.2](03-software-development/VALIDATION_EFFICIENCY_PREVIEW.md)

#### Examples | نمونهٔ فرمان‌های v0.2

دستورهای زیر برای پروژه‌ای هستند که فایل‌های استاندارد در آن نصب شده و مسیرها و داده‌های مورد نیاز قبلاً به‌صورت محلی تهیه و بازبینی شده‌اند. از ریشهٔ مخزن استاندارد، به‌جای `tools/pori-standard/` از `03-software-development/tools/` استفاده کنید. اجرای همهٔ ابزارها پشت سر هم لازم نیست.

**1 — Token Intelligence:** از یک فایل UTF-8 مربوط به یک invocation از `codex exec --json` استفاده کنید. خود ابزار Codex را اجرا نمی‌کند، پوشه‌های Session را اسکن نمی‌کند و داده ارسال نمی‌کند.

~~~powershell
python -B tools/pori-standard/pori_usage.py report .pori-local/usage-before.jsonl
python -B tools/pori-standard/pori_usage.py compare .pori-local/usage-before.jsonl .pori-local/usage-after.jsonl --comparable-reviewed
~~~

مقادیر ناموجود ناشناخته‌اند؛ ورودی cacheشده زیرمجموعهٔ input و reasoning زیرمجموعهٔ output است. آن‌ها را دوباره جمع نکنید. مقایسه به هم‌ارزی شرایط و پذیرش مستقل نیاز دارد.

**2 — Smart Gate Planner:** ابتدا policy و Snapshot واقعی و بازبینی‌شده را طبق راهنما تهیه کنید. فایل‌های زیر صرفاً نمونه هستند و آمادهٔ اجرای واقعی نیستند: [policy](03-software-development/templates/PORI_EFFICIENCY_GATE_POLICY.json.example) و [snapshot](03-software-development/templates/PORI_EFFICIENCY_GATE_SNAPSHOT.json.example).

~~~powershell
python -B tools/pori-standard/pori_gate_plan.py plan --project . --policy .pori-local/gate-policy.json --snapshot .pori-local/gate-snapshot.json --requested PACKAGE
~~~

Planner رأساً Git را اجرا یا تازگی Snapshot را احراز نمی‌کند. هیچ Build، Test، Skip یا پذیرش خودکار ندارد.

**3 — Capsule v0.2:** تنها روی Run ID معتبر و evidence واقعی Pori کار می‌کند. RUN_ID و SHA256 را با مقادیر واقعی جایگزین کنید.

~~~powershell
python -B tools/pori-standard/pori_capsule_v2.py --project . --run-id RUN_ID --step 1 inspect --profile auto
python -B tools/pori-standard/pori_capsule_v2.py --project . --run-id RUN_ID --step 1 expand --sha256 SHA256 --start 20 --count 10 --reviewed-content
~~~

Inspect متن خام لاگ را نمایش نمی‌دهد. Expand تنها با بررسی قبلی مجاز بودن متن، حداکثر ۴۰ خط، ۱۰۲۴ بایت برای هر خط منتخب و سقف مشترک خروجی عمل می‌کند. پروفایل‌ها سرنخ‌اند، نه اثبات علت خطا.

**4 — Context Budget Inspector:** فایل‌های مشخص و مرتبط را بررسی کنید.

~~~powershell
python -B tools/pori-standard/pori_context.py --project . --file AGENTS.md --file CURRENT_STATE.md --reviewed-files
~~~

حداکثر ۱۶ فایل منتخب، ۶۴ KiB برای هر فایل و ۲۵۶ KiB مجموع ورودی. هیچ متن دستوری منتشر یا بازنویسی نمی‌شود. اندازهٔ بایت، شمارش واقعی توکن نیست.

**5 — Index v0.2:** ابتدا طبق راهنمای v0.1، ignore واقعی، untracked بودن store، ایجاد مجاز `.pori-local/` و محدودهٔ source را بررسی کنید. مثال src را با محدودهٔ مجاز واقعی جایگزین کنید.

~~~powershell
python -B tools/pori-standard/pori_index.py --project . refresh --scope src --approved-local-store
python -B tools/pori-standard/pori_index_v2.py --project . query --name calculate --path src --kind function --match exact --limit 8 --reviewed-scope
~~~

Index v0.2 فرمت cache را تغییر نمی‌دهد و refresh خودکار ندارد. نتیجهٔ خالی اثبات نبود نماد نیست؛ import hints جایگزین graph وابستگی یا تحلیل معنایی نمی‌شوند. مسیرها و نام نمادها نیز می‌توانند محرمانه باشند.

### ابزارهای اختیاری در یک نگاه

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

### الگوهای مهم پروژهٔ مقصد

| گروه | فایل‌های مهم |
| --- | --- |
| تعریف پروژه | [PROJECT_BRIEF](03-software-development/templates/PROJECT_BRIEF.md)، [ARCHITECTURE](03-software-development/templates/ARCHITECTURE.md)، [DECISIONS](03-software-development/templates/DECISIONS.md)، [ROADMAP](03-software-development/templates/ROADMAP.md) |
| Context و ادامهٔ کار | [AGENTS](03-software-development/templates/AGENTS.md)، [CURRENT_STATE](03-software-development/templates/CURRENT_STATE.md)، [RUN_STATE](03-software-development/templates/RUN_STATE.md) |
| کیفیت و انتشار | [TEST_GATES](03-software-development/templates/TEST_GATES.md)، [ACCEPTANCE](03-software-development/templates/ACCEPTANCE.md)، [RELEASE_CHECKLIST](03-software-development/templates/RELEASE_CHECKLIST.md) |
| امنیت و وابستگی | [SECURITY](03-software-development/templates/SECURITY.md)، [DEPENDENCIES](03-software-development/templates/DEPENDENCIES.md)، [PLUGIN_REVIEW](03-software-development/templates/PLUGIN_REVIEW.md) |
| گزارش و شواهد | [BUILD_RECEIPT](03-software-development/templates/BUILD_RECEIPT.md)، [TASK_REPORT](03-software-development/templates/TASK_REPORT.md)، [metrics.csv](03-software-development/templates/metrics.csv) |
| CI/CD | [CI_POLICY](03-software-development/templates/CI_POLICY.md)، [CI_FAILURE_REPORT](03-software-development/templates/CI_FAILURE_REPORT.md)، [ci-metrics.csv](03-software-development/templates/ci-metrics.csv) |

CURRENT_STATE وضعیت پایدار و مختصر پروژه است؛ RUN_STATE زنده در `.pori-local/RUN_STATE.md` به Checkpoint اجرای جاری اختصاص دارد. تاریخچهٔ بلندمدت در Git و CHANGELOG بماند، نه در Context ثابت عامل.

[همهٔ الگوها](03-software-development/templates/) · [پروفایل‌های نمونه](03-software-development/examples/profiles/) · [نمونه‌های غیرفعال CI](03-software-development/examples/ci/) · [نمونه‌های غیرفعال Codex](03-software-development/examples/codex/) · [Schemaها](03-software-development/schemas/)

---

## Resource measurement

### روش اثبات کاهش مصرف توکن و هزینه

صرفه‌جویی در بایت، کاهش فضای Temp، کاهش زمان runner و کاهش مصرف توکن شاخص‌های متفاوتی هستند. هیچ‌کدام به‌تنهایی اثبات کاهش سهمیه یا هزینهٔ اشتراک Codex نیستند.

برای یک پایلوت معتبر، سه کار قابل قیاس (اصلاح کوچک، تغییر ماژول، نقطهٔ عطف) انتخاب کنید. در آزمایش بدون و با Pori، مدل، effort، نسخهٔ سورس، محیط، Context اولیه و معیار پذیرش را ثابت نگه دارید. تکرار کافی و هزینهٔ آماده‌سازی/نگهداری نیز لحاظ شود.

| Metric | شیوهٔ ثبت |
| --- | --- |
| Input / cached input / output / reasoning | از Usage واقعی قابل دسترس؛ اجزای زیرمجموعه دوباره جمع نشوند |
| Tool calls / build / retry / compaction | از شواهد قابل مشاهده؛ در نبود داده unknown |
| Elapsed time / disk / scratch | رسید اجرای واقعی؛ مستقل از مصرف توکن |
| Acceptance / test failures / skips | معیار یکسان و شاهد مستقل |
| API cost / subscription quota | دادهٔ جداگانهٔ معتبر، در صورت دسترس؛ نه تخمین از دیسک یا تعداد خطوط |

فرمول کاهش هر شاخص قابل قیاس: `(before - after) / before * 100`، مشروط بر مثبت بودن before. این فرمول جای آزمایش واقعی را نمی‌گیرد و نتیجهٔ کم‌هزینه‌تر با پذیرش ناموفق، موفقیت محسوب نمی‌شود.

[طرح سنجش قبل/بعد](03-software-development/examples/measurement-plan.fa.md) · [نمونهٔ دادهٔ سنجش](03-software-development/examples/metrics.example.json) · [قرارداد سنجه‌ها](03-software-development/schemas/metrics.schema.json)

---

## Security and privacy

Pori's optional analysis utilities are intended to run locally without additional AI models, independent network requests or external package dependencies. The execution environment and any content passed to an external coding agent remain separate trust boundaries.

- اجرای محلی یعنی ابزار در Python همان دستگاه یا محیط انتخاب‌شده اجرا شود؛ Cloud Runner به معنی اجرای روی رایانهٔ شخصی نیست.
- دفاع audit در CLIهای محلی علیه رویدادهای socket/process و برخی مسیرهای اجرای کد، sandbox سیستم‌عامل یا تضمین علیه مفسر آلوده، فایل‌سیستم خصمانه، race یا mount شبکه‌ای نیست.
- runner پایه فرمان‌های بازبینی‌شدهٔ پروژه را اجرا می‌کند. رفتار شبکه و پردازش فرزند آن فرمان‌ها مستقل از محدودیت ابزارهای تحلیلی است.
- خروجی ابزار، مسیرها، نام نمادها و لاگ‌ها ممکن است دادهٔ حساس باشند. اگر خروجی به Codex ابری داده شود، ممکن است وارد Context مدل شود؛ فقط اطلاعات بازبینی و مجازشده را ارائه کنید.
- گزینه‌های `--reviewed-content` و `--reviewed-files` اعلام بازبینی اپراتورند؛ پاک‌ساز خودکار رازها یا مجوز امنیتی نیستند.
- `.pori-local/`، شواهد خام، history، دادهٔ واقعی، توکن‌ها، credential، source خصوصی و cache پروژه را در Git عمومی ثبت نکنید.
- پاک‌سازی فقط برای scratch متعلق به همان اجرا پس از کنترل مالکیت، توقف فرایندها و حفظ artifact لازم است. در شکست، قفل، لینک، لغو یا ابهام داده حفظ شود.
- هیچ ابزار اختیاری مجوز تست حساس، پذیرش مستقل، ادغام، انتشار یا عملیات مخرب ایجاد نمی‌کند.

[راهنمای امنیت ابزارهای محلی](03-software-development/templates/PORI_LOCAL_TOOLS.md) · [محدودیت‌های v0.2](03-software-development/templates/PORI_EFFICIENCY_PREVIEW.fa.md) · [الگوی امنیت پروژه](03-software-development/templates/SECURITY.md)

---

## Validation

### Recorded evidence | شواهد ثبت‌شده

| Suite | Recorded result | Scope |
| --- | --- | --- |
| Core v1.0 | 16/16 | Historical isolated Linux tests |
| CI Triage | 8/8 | Isolated Linux tests, v1.1.0-rc.1 |
| Adaptive Memory v1.0 | 22/22 | Recorded isolated synthetic tests |
| Local Tools v0.1 | 20/20 | Isolated Linux/Python 3.13.5, 7.717 s |
| Efficiency Preview v0.2 | 28/28 | Historical isolated run; also passed in the 1.2 candidate recheck |
| Evidence-driven 1.2 + v0.2 | 57/57 | Reconstructed Linux/Python 3.13.5 subset: 29 new + 28 regression; no real Codex calls, not the full checkout suite |

این جدول بازتاب شواهد ثبت‌شده در مستندات است. نتایج ردیف‌ها را با هم به‌عنوان یک اجرای کامل و موفق روی HEAD فعلی جمع نکنید. آزمون ابزار قطعی جای ارزیابی رفتار عامل، آزمون Windows یا بنچمارک توکن واقعی را نمی‌گیرد.

[VALIDATION.md](03-software-development/VALIDATION.md) · [VALIDATION_EFFICIENCY_PREVIEW.md](03-software-development/VALIDATION_EFFICIENCY_PREVIEW.md) · [VALIDATION_EVIDENCE_PREVIEW.md](03-software-development/VALIDATION_EVIDENCE_PREVIEW.md)

### Reproduce tests

از ریشهٔ مخزن استاندارد، در Checkout جداگانه و با دادهٔ ساختگی:

~~~powershell
python -B -m unittest discover -s 03-software-development/tests -v
python -B -m unittest discover -s 03-software-development/.agents/skills/pori-adaptive-memory/tests -v
~~~

برای اجرای مستقل افزونه‌ها:

~~~powershell
python -B -m unittest discover -s 03-software-development/tests -p test_pori_optional_local.py -v
python -B -m unittest discover -s 03-software-development/tests -p test_pori_efficiency_preview.py -v
~~~

در پروژهٔ نصب‌شده، آزمون ابزارها در `tools/pori-standard/tests/` قرار دارد. نتیجهٔ جدید، نسخهٔ Python، سیستم‌عامل، SHA، scope و موارد skip/fail را ثبت کنید.

### Remaining validation | اعتبارسنجی باقی‌مانده

- [ ] اجرای یکپارچهٔ مجموعهٔ کامل آزمون‌های موجود روی نسخهٔ مورد پذیرش.
- [ ] آزمون واقعی Windows 10، NTFS، junction/reparse، قفل فایل، لغو و پایان فرایندهای فرزند.
- [ ] سازگاری ثبت Usage با نسخهٔ واقعی Codex CLI در محیط مقصد.
- [ ] بنچمارک تکرارشوندهٔ مصرف توکن همراه با معیار پذیرش یکسان.
- [ ] بازبینی مستقل امنیت، مجوزها و در صورت نیاز ایزوله‌سازی شبکه در سطح OS.
- [ ] پذیرش انسانی پروژهٔ مقصد و گیت‌های لازم پیش از انتشار.

وجود این چک‌لیست به معنی اجرای کار در پس‌زمینه یا تضمین انتشار نیست.

---

## FAQ

**آیا Pori مدل هوش مصنوعی جدید است؟** خیر. استاندارد، اسکیل و ابزار کمکی است. Codex یا عامل انتخاب‌شده به‌صورت مستقل کار می‌کند.

**آیا با اشتراک Codex می‌توان استفاده کرد؟** ابزارهای محلی اختیاری به API اضافی نیاز ندارند؛ قابلیت اجرای فرمان و دسترسی عامل به ابزارها به محیط و نسخهٔ نصب‌شده بستگی دارد. Pori دسترسی اشتراک یا محدودیت آن را تغییر نمی‌دهد.

**آیا باید هر بار تمام اسکیل‌ها را بخوانم؟** خیر. فقط metadata و فایل مرتبط طبق رفتار عامل و نیاز واقعی؛ README کامل نباید دستور دائمی Task باشد.

**آیا Gate Planner از اجرای تست تکراری جلوگیری قطعی می‌کند؟** خیر. درخواست تکراری را از روی دادهٔ بازبینی‌شده نشان می‌دهد؛ تصمیم و اجرای گیت مستقل‌اند. هیچ تست یا کنترل لازم را خودکار Skip نمی‌کند.

**آیا Index یا Capsule اطلاعات را فشرده یا خلاصهٔ معنایی می‌کنند؟** ابزارهای قطعی برای انتخاب محدود سرنخ‌ها و بازیابی متن مجازند؛ مدل معنایی اضافی ندارند و جای اصل شاهد را نمی‌گیرند.

**آیا درصد کاهش مصرف توکن مشخص است؟** هنوز خیر. شواهد فعلی، تست‌های قطعی ابزارند؛ درصد معتبر به بنچمارک واقعی قبل/بعد نیاز دارد.

**آیا نصب استاندارد به پروژهٔ موجود آسیب می‌زند؟** Bootstrap فقط فایل‌های مفقود را کپی می‌کند، ولی پذیرش و ادغام AGENTS، ignore و گیت‌ها نیازمند بازبینی دستی است. ابتدا dry-run روی Checkout جداگانه انجام دهید.

**آیا Windows پشتیبانی قطعی دارد؟** ابزارها برای Windows/Linux طراحی شده‌اند؛ اعتبارسنجی عملی Windows هنوز لازم است. پیش از استفادهٔ واقعی، آزمون‌های محیط مقصد انجام شوند.

---

## Documentation

| موضوع | مرجع |
| --- | --- |
| ورودی اصلی استاندارد | [Development README](03-software-development/README.md) |
| قوانین و پوشش | [STANDARD.fa.md](03-software-development/STANDARD.fa.md) / [TRACEABILITY.md](03-software-development/TRACEABILITY.md) |
| شروع، پذیرش و ارتقا | [New project](03-software-development/START_NEW_PROJECT.fa.md) / [Existing project](03-software-development/ADOPT_EXISTING_PROJECT.fa.md) / [Upgrade](03-software-development/UPGRADE_FROM_1.0.fa.md) |
| Build, Test, CI/CD | [Tools](03-software-development/TOOLS.fa.md) / [CI/CD Standard](03-software-development/CI_CD_STANDARD.fa.md) |
| Adaptive Memory | [Guide](03-software-development/.agents/skills/pori-adaptive-memory/README.fa.md) |
| Local v0.1 / Efficiency v0.2 | [Local Tools](03-software-development/templates/PORI_LOCAL_TOOLS.md) / [Efficiency Preview](03-software-development/templates/PORI_EFFICIENCY_PREVIEW.fa.md) |
| آزمون و محدودیت‌ها | [Validation](03-software-development/VALIDATION.md) / [v0.2 validation](03-software-development/VALIDATION_EFFICIENCY_PREVIEW.md) |
| منابع طراحی و اطلاعات نسخه | [SOURCES.md](03-software-development/SOURCES.md) / [CHANGELOG.md](CHANGELOG.md) / [VERSION](VERSION) |

## Contributing

Contributions are welcome through issues and reviewed pull requests. Start with a clear problem statement and a reproducible synthetic example; identify the affected rule or tool, preserve existing evidence and document any trade-offs.

- برای تغییر کد، تست رگرسیون متناسب و شواهد واقعی ارائه کنید.
- قابلیت‌های اختیاری را بدون نیاز روشن و بازبینی به مسیر اجباری عامل اضافه نکنید.
- هیچ وابستگی خارجی، فراخوانی مدل اضافی، ارسال خودکار داده یا تغییر سراسری تنظیمات بدون بررسی و مجوز اضافه نکنید.
- از انتشار دادهٔ محرمانه یا log واقعی خودداری کنید؛ نمونهٔ ساختگی کافی است.
- تغییرات، مجوز و انتساب را حفظ کنید؛ ادعای نتیجهٔ آزمون یا صرفه‌جویی بدون شاهد نکنید.

[Issue tracker](https://github.com/mehdiporbaba/Pori-ai-Standard/issues) · [Pull requests](https://github.com/mehdiporbaba/Pori-ai-Standard/pulls) · [Repository guidance](AGENTS.md)

## Support

**Mehdi Porbaba — Pori AI Standard**

- Official website / وب‌سایت رسمی: [baranai.ir](https://baranai.ir)
- Telegram / تلگرام: [@porbaba](https://t.me/porbaba)
- Source and issue tracker: [mehdiporbaba/Pori-ai-Standard](https://github.com/mehdiporbaba/Pori-ai-Standard)
- [Support guidelines](SUPPORT.md)

When reporting a problem, include only a sanitized description, relevant version, and reproducible synthetic example. Do not send credentials, private source, personal data or raw production logs. These are optional contact channels; the tools do not contact them automatically.

## License

The original development standard, skills, tools, templates and accompanying documentation in this licensed snapshot are available under the [Apache License, Version 2.0](LICENSE). See [NOTICE](NOTICE) for the applicable copyright, attribution, and scope.

You may fork, use, modify, and redistribute the covered material, including for commercial purposes, under the terms of the license. Preserve the required notices, provide the license, and mark modified files as required by section 4. The upstream project and creator are **Pori AI Standard — Mehdi Porbaba (@mehdiporbaba)**. A different repository name is permitted; do not imply endorsement or use trademarks beyond the license's terms.

استفاده، Fork، تغییر و بازتوزیع بخش‌های مشمول مجوز، حتی برای کاربرد تجاری، مطابق Apache 2.0 مجاز است. هنگام بازتوزیع، اعلامیه‌های لازم حق مؤلف و انتساب، متن مجوز و اعلام تغییرات را طبق بند ۴ حفظ کنید. نام و نشانی پروژه اصلی در NOTICE ثبت شده است.

این مجوز به آثار خارج از دامنه اعلام‌شده، دارایی‌های ثالث، علائم تجاری و مواد دارای حقوق مستقل تسری ندارد. مجوز فقط برای محتوای توسعهٔ اصیل این snapshot و مستندات همراه آن است. در صورت انتقال الگوها یا ابزارها به پروژه دیگر، NOTICE و LICENSE مربوط به فایل‌های اقتباس‌شده را حفظ کنید؛ مجوز کد مستقل پروژه مقصد تغییر نمی‌کند.

---

**Pori AI Standard — My Choice Your Goals**

*Reduce unnecessary work. Preserve evidence. Build with accountability.*
