# Pori Evidence-driven Optimization 1.2 — review preview


<div dir="rtl" lang="fa" align="right">

**وضعیت:** پیش‌نمایش قابل بازبینی روی هسته <span dir="ltr">1.1.0-rc.1</span> و <span dir="ltr">Efficiency v0.2</span>. هیچ درصد صرفه‌جویی واقعی و هیچ n* واقعی هنوز اندازه‌گیری نشده است. ابتدا این راهنما را فقط برای پایلوت یا بررسی قابلیت مربوط بخوانید؛ اجرای دائمی و بارگذاری اجباری ممنوع.

## ۱. ترتیب سرمایه‌گذاری


| لایه | اجزا | تصمیم |
|---|---|---|
| هسته پایدار | AGENTS کوتاه، policy مربوط، استاندارد ۶۰ بندی و گیت پذیرش | ضروری؛ کوچک و بدون state متغیر |
| مسیر پایلوت | Capsule موجود، Handoff، Usage و <span dir="ltr">Context Inspector</span>، <span dir="ltr">`pori_evidence.py`</span> و <span dir="ltr">`pori_capture.py`</span> | فقط در ارزیابی انتخابی؛ ابزارهای اولویت‌دار برای سنجش |
| آزمایش اختیاری | <span dir="ltr">Index v0.2</span>، <span dir="ltr">Smart Gate Planner</span>، <span dir="ltr">Adaptive Memory</span> و Doctor | حفظ سازگاری؛ توسعه و استفاده فقط با شاهد بازده؛ ابزار native مانند rg و Git انتخاب نخست در کار ساده |


ابزار تازه یا اسکیل اجباری اضافه نشود مگر پس از اثبات مشکل و بازده. پنج اسکیل، گیت‌ها و تمام کنترل‌های کیفیت قبلی پابرجا هستند. هیچ <span dir="ltr">Hook/Daemon/Proxy/MCP</span>، API یا مدل اضافی و هیچ فعال‌سازی خودکار CI وجود ندارد. نسخه پایه در VERSION تغییر نکرده؛ نام <span dir="ltr">1.2</span> نشان‌دهنده مسیر بازبینی این افزونه است، نه انتشار پایدار.

## ۲. Context و Prompt Cache


در هر موج با مدل و مجموعه ابزار مناسب و ثابت، AGENTS و دستورهای دائمی را بدون تاریخ/<span dir="ltr">HEAD/NEXT</span> نگه دارید. state متغیر در فایل محلی یا انتهای پیام تازه؛ فقط بخش لازم و مرتبط خوانده شود. تنظیم واقعی ترتیب Context، cache، compaction و ابزارها تحت اختیار <span dir="ltr">Codex/harness/provider</span> است؛ Pori آن را کنترل یا تضمین نمی‌کند. اگر تغییر مدل/قواعد امنیتی لازم است آن را صرفاً برای حفظ Cache به تعویق نیندازید. پس از compaction تطابق <span dir="ltr">HEAD/diff/</span>محیط و اصل شواهد را بررسی کنید. فقط اگر همان بازه و هش محتوا واقعاً هنوز در context قابل دسترس است بازخوانی را حذف کنید؛ هش برابر خودِ محتوا نیست. هیچ کش پذیرش تست وجود ندارد.

برای پذیرش AGENTS جدید در پروژه موجود، ابتدا diff و merge دستی. سیاست‌های کامل قبلی در <span dir="ltr">`PORI_ENGINEERING_POLICY.md`</span> و برای مخزن مرجع در <span dir="ltr">`REFERENCE_REPOSITORY_POLICY.md`</span> حفظ شده‌اند. bootstrap فایل موجود را overwrite نمی‌کند. بودجه 1024 بایت برای **هر فایل منتخب AGENTS** است، نه سقف تضمین‌شده کل prefix؛ سربار <span dir="ltr">skill metadata</span>، AGENTSهای تو در تو و تنظیمات harness باید جداگانه اندازه‌گیری شوند. هیچ قاعده ضروری به دلیل بودجه حذف نشود.

### Dogfooding محلی


از ریشه مخزن استاندارد، بررسی روی فایل‌های صریحاً منتخب؛ خروجی شمار و بایت، نه محتوای فایل:

</div>

```powershell
python -B 03-software-development/tools/pori_evidence.py context-gate --project . --file AGENTS.md --file 03-software-development/templates/AGENTS.md --file 03-software-development/.agents/skills/pori-efficient-development/SKILL.md --file 03-software-development/.agents/skills/pori-context-handoff/SKILL.md --file 03-software-development/.agents/skills/pori-adaptive-memory/SKILL.md --file 03-software-development/.agents/skills/pori-ci-triage/SKILL.md --file 03-software-development/.agents/skills/pori-task-cleanup/SKILL.md
```


<div dir="rtl" lang="fa" align="right">

خروجی <span dir="ltr">`context_budget_pass`</span> یا <span dir="ltr">`context_budget_fail`</span> (<span dir="ltr">exit 1</span> برای تجاوز؛ <span dir="ltr">exit 2</span> برای refusal). نتیجه فعلی در <span dir="ltr">VALIDATION_EVIDENCE_PREVIEW.md</span> ثبت شده است. این یک گیت **محلی اختیاری** در بازبینی نسخه است، نه CI شبکه‌ای یا اجرای اجباری بعد از هر task. <span dir="ltr">`pori_context.py`</span> قبلی برای سازگاری باقی است؛ بودجه پیشنهادی قبلی را با گیت سخت جدید اشتباه نگیرید. شمار بایت معادل توکن و metadata تخمینی معادل بار واقعی harness نیست.

## ۳. ابزارهای جدید و مرز اختیار


<span dir="ltr">`pori_evidence.py`</span> با کتابخانه استاندارد Python و ابزارهای موجود کار می‌کند. مسیرهای <span dir="ltr">`record`</span>, <span dir="ltr">`benchmark`</span>, <span dir="ltr">`context-gate`</span>, <span dir="ltr">`checkpoint`</span>, <span dir="ltr">`read`</span>, <span dir="ltr">`log`</span> فقط خواندنی‌اند؛ <span dir="ltr">audit guard</span> برای مسدودکردن درخواست‌های شبکه/اجرای فرایند در CLI تحلیل، دفاع تکمیلی است و <span dir="ltr">OS sandbox</span> نیست. <span dir="ltr">`pori_capture.py run`</span> استثنای صریح: یک <span dir="ltr">Codex CLI</span> موجود و انتخاب‌شده توسط اپراتور را با argv مشخص اجرا می‌کند؛ خود wrapper مدل/API یا ارسال مستقل ندارد. <span dir="ltr">`finalize`</span> فقط تحلیل محلی است. اجرای واقعی Codex همان ارتباط معمول Codex با مدل را دارد و می‌تواند مطابق config و sandbox آن رفتار کند. هیچ تضمین قطع شبکه در فرایند Codex، فرایند فرزند یا فایل‌سیستم اشتراکی نمی‌دهیم. اگر سیاست داده اجازه نمی‌دهد، <span dir="ltr">`run`</span> را اجرا نکنید.

همه مثال‌های بعد برای ابزار نصب‌شده در <span dir="ltr">`tools/pori-standard/`</span> پروژه مقصد هستند. در checkout مخزن مرجع، از <span dir="ltr">`03-software-development/tools/`</span> استفاده کنید. نیازمندی <span dir="ltr">Python 3.11+</span>؛ Windows واقعی و نصب/فرمان Codex روی آن هنوز احراز نشده‌اند.

## ۴. Measurement first — ثبت صریح داده


### آماده‌سازی قبل از هر پایلوت


- نسخه CLI، مدل، effort، sandbox و محیط یکسان؛ دو checkout ایزوله از یک baseline یکسان. هر اجرا با reset **ایمن به snapshot مستقل قبلی** (نه پاک‌کردن تغییرات کاربر) و معیار پذیرش یکسان شروع شود. اختلاف عمدی فقط intervention مشخص باشد. شرایط cache گرم/سرد را از قبل به‌عنوان stratum تعریف کنید؛ <span dir="ltr">warm/cold</span> اعلام اپراتور است نه شاهد hit واقعی پلتفرم. <span dir="ltr">`unknown`</span> واجد درصد پایلوت نیست.
- <span dir="ltr">task_id</span> و variant غیرحساس؛ <span dir="ltr">`variant`</span> برای هر آزمایش جدا مانند <span dir="ltr">`full`</span>, <span dir="ltr">`capsule`</span>, <span dir="ltr">`handoff`</span>, <span dir="ltr">`read`</span>, <span dir="ltr">`index`</span>, <span dir="ltr">`gate`</span>، در baseline و pori یکسان. <span dir="ltr">`repeat`</span> و <span dir="ltr">`order`</span> شناسه جفت‌اند. <span dir="ltr">`head`</span> از Git، <span dir="ltr">`task_sha256`</span> از بایت دقیق <span dir="ltr">UTF-8 prompt</span>، <span dir="ltr">`agents_sha256`</span> از AGENTS همان arm. <span dir="ltr">`environment_sha256`</span> اثر انگشت محیط/<span dir="ltr">CLI/config/tools</span> (جز تفاوت عمدی درمان)، <span dir="ltr">`initial_state_sha256`</span> اثر انگشت وضعیت پایه و Context اولیه قابل قیاس (جز درمان)، <span dir="ltr">`acceptance_sha256`</span> اثر انگشت قرارداد پذیرش. wrapper فقط هش <span dir="ltr">prompt/AGENTS</span> و فایل اجرایی را واقعاً بررسی می‌کند؛ سایر fingerprintها، نسخه و ترتیب بازبینی اپراتورند، نه کشف خودکار.
- فایل‌های داده را در محل خصوصی واقعی بیرون <span dir="ltr">workspace/</span>مخزن و خارج از sync عمومی نگه دارید. مثال <span dir="ltr">D:/PoriPilot</span> و فایل‌های نمونه را با مسیر واقعی مجاز جایگزین کنید. stdout و stderr خام در <span dir="ltr">Git/prompt</span> قرار نگیرند. برای هر اجرا شناسه جداگانه؛ نسخه‌های قبلی بی‌دلیل پاک نشوند.

نمونه‌های inert در <span dir="ltr">`PORI_EVIDENCE_METADATA.json.example`</span> و <span dir="ltr">`PORI_EVIDENCE_OBSERVATIONS.json.example`</span>. به فایل خصوصی کپی و مقادیر واقعی را وارد کنید؛ <span dir="ltr">`reviewed:true`</span> فقط پس از بازبینی واقعی. مشاهده <span dir="ltr">files_touched</span>، <span dir="ltr">human_interventions</span>، builds، retries، compactions و refusals از شواهد اپراتور ثبت شود؛ اگر قابل مشاهده نیست null، نه صفر حدسی. gate واقعی و acceptance مستقل؛ <span dir="ltr">`pass`</span> با معیار پذیرش از پیش ثبت‌شده، نه صرفاً <span dir="ltr">exit=0</span>. متن فایل یا نام فایل‌های تغییرکرده را به گزارش عمومی وارد نکنید؛ فقط شمار.

### راه A: Capture از Codex CLI موجود (اختیاری)


باینری واقعی و مطمئن Codex (نه <span dir="ltr">`.cmd`</span>، <span dir="ltr">`.bat`</span> یا <span dir="ltr">`.ps1`</span> و نه لینک/reparse)، مسیر <span dir="ltr">prompt UTF-8</span> و metadata را مشخص کنید. نسخه نصب‌شده و پشتیبانی از <span dir="ltr">`exec --json --sandbox ... --model ... -c model_reasoning_effort=... -`</span> را قبلاً با راهنمای همان CLI احراز کنید. wrapper نیاز به AGENTS واقعی دارد؛ اگر baseline فاقد آن است، راه B را استفاده کنید تا درمان مصنوعی تحمیل نشود. با <span dir="ltr">`Get-FileHash`</span> <span dir="ltr">SHA-256</span> باینری را بررسی و جایگزین کنید:

</div>

```powershell
Get-FileHash -Algorithm SHA256 D:/Path/To/codex.exe
python -B tools/pori-standard/pori_capture.py run --project . --store D:/PoriPilot --executable D:/Path/To/codex.exe --executable-sha256 <64_HEX> --prompt-file D:/PoriPilot/task.txt --metadata D:/PoriPilot/meta.json --approved-codex-run --timeout 3600
```


<div dir="rtl" lang="fa" align="right">

<span dir="ltr">`<64_HEX>`</span> را قبل از اجرا با هش lowercase واقعی جایگزین کنید. sandbox فقط <span dir="ltr">read-only</span> یا <span dir="ltr">workspace-write</span>، هیچ bypass مجوز، shell، retry، config سراسری یا trust خودکار نیست؛ stdin از prompt بازبینی‌شده. <span dir="ltr">`--approved-codex-run`</span> اجازه همان یک invocation است. runner زمان <span dir="ltr">wall-clock</span>، <span dir="ltr">exit code</span>، وضعیت و <span dir="ltr">SHA stdout</span> را در پوشه جدید <span dir="ltr">`pori-capture-<id>`</span> ثبت می‌کند. metadata، <span dir="ltr">stdout.jsonl</span> و <span dir="ltr">stderr.log</span> خصوصی باقی می‌مانند. خروجی ابزار فقط شمار و شناسه است. <span dir="ltr">Raw capture</span> هنگام نوشتن **سقف سخت دیسک ندارد**؛ محل خصوصی دارای سهمیه و فضای کافی و timeout بررسی‌شده انتخاب کنید؛ تحلیل stdout سقف 256 MiB دارد. <span dir="ltr">timeout/interrupt</span> فقط درباره فرایند مستقیم گزارش می‌شود؛ توقف کل <span dir="ltr">process tree</span> و پاک‌سازی خودکار تضمین نمی‌شود. Capture ناقص/خراب، hash تغییرکرده یا شواهد ناقص قبولی محسوب نمی‌شوند.

بعد از کنترل مستقل کیفیت و تکمیل observations، خروجی JSONL خام را دوباره به مدل ندهید. خروجی کم‌حجم finalize را در فایل <span dir="ltr">JSON UTF-8</span> مستقل ذخیره کنید:

</div>

```powershell
python -B tools/pori-standard/pori_capture.py finalize --folder D:/PoriPilot/pori-capture-<id> --observations D:/PoriPilot/obs.json | Set-Content -Encoding ascii D:/PoriPilot/record-t1-a.json
```


<div dir="rtl" lang="fa" align="right">

<span dir="ltr">`<id>`</span> را جایگزین کنید؛ stdout باید JSON معتبر باشد و <span dir="ltr">exit code</span> را بررسی کنید. خروجی refusal، record معتبر نیست. <span dir="ltr">`Set-Content -Encoding ascii`</span> برای <span dir="ltr">JSON escape</span> شده خروجی ابزار و جلوگیری از <span dir="ltr">UTF-16 PowerShell</span> مناسب است. هیچ نشست دسکتاپ/<span dir="ltr">TUI/</span>جلسه resumed را خودکار ثبت نمی‌کند.

### راه B: JSONL از اجرای موجود


بدون wrapper و بدون اجرای اضافه مدل، capture کامل یک invocation صریح <span dir="ltr">`codex exec --json`</span> را انتخاب کنید. <span dir="ltr">wall-ms/exit-code</span> واقعی از رسید اجرا؛ اعداد زیر فقط جای‌نگهدار فرمان‌اند، نه داده نمونه قابل انتشار. metadata و observations باید واقعی باشند.

</div>

```powershell
python -B tools/pori-standard/pori_evidence.py record --capture D:/PoriPilot/existing.jsonl --metadata D:/PoriPilot/meta.json --observations D:/PoriPilot/obs.json --wall-ms <REAL_MS> --exit-code <REAL_EXIT> | Set-Content -Encoding ascii D:/PoriPilot/record-t1-a.json
```


<div dir="rtl" lang="fa" align="right">

<span dir="ltr">`pori_usage.report`</span> شمارها و SHA بایت‌های Capture را در همان گذر stream می‌گیرد؛ schema قبلی خروجی بدون hash تغییر نکرده. Parser تک turn است؛ Capture چند turn یا ناقص را حدس نمی‌زند. input شامل <span dir="ltr">cached input</span> و output شامل reasoning در صورت ارائه این سنجه‌هاست؛ دوباره جمع نمی‌شوند. <span dir="ltr">`total_tokens=input+output`</span>، <span dir="ltr">`uncached=input-cached`</span> و <span dir="ltr">`cache_fraction=cached/input`</span>؛ <span dir="ltr">cache write/Reasoning</span> ناموجود null. آمار اجرا/تعداد فایل/Refusal اپراتور مستقل؛ هزینه API، سهمیه اشتراک و قیمت cached از این داده استنتاج نمی‌شوند. <span dir="ltr">Capture hash</span> تکراری یا بازوی تکراری رد می‌شود، اما hash و attestation اثبات خودکار صحت همه داده‌های کاربر یا عدم دستکاری نیستند.

## ۵. پروتکل پایلوت و n*


ابتدا چند جفت جهت‌دار برای اشکال‌زدایی، سپس **20 تا 30 task متمایز** با هر سه نوع <span dir="ltr">small/module/milestone</span>، در هر stratum و variant جدا. برای هر task حداقل دو جفت <span dir="ltr">baseline/pori</span> با ترتیب AB و BA؛ یعنی حداقل 80 تا 120 invocation اگر دو تکرار جفتی برای 20 تا 30 task انجام شود. تعداد را قبل از اجرا با بودجه و ریسک تعیین کنید؛ هزینه پایلوت خود بخشی از ارزیابی است. از taskهای شکست‌خورده گزارش بگیرید؛ حذف <span dir="ltr">cherry-picked</span> ممنوع. به یک جفت برچسب <span dir="ltr">case study</span> بدهید، نه درصد عمومی. ابزار <span dir="ltr">`benchmark`</span> metadata جفت‌ها، stratum مدل/<span dir="ltr">effort/CLI/sandbox/environment/cache/source</span> و تکرار هر task را بررسی می‌کند. کیفیت <span dir="ltr">`pass/fail/unknown/incomplete`</span> و موارد رد/ناقص جدا دیده می‌شوند؛ وجود ردشدگی، stratum ناهمگون یا تعداد/تکرار ناکافی وضعیت <span dir="ltr">`case_study_only`</span> می‌دهد، درصد و n* معتبر منتشر نمی‌شود.

فایل <span dir="ltr">manifest JSON</span> به شکل آرایه مسیرهای نسبی از پوشه خصوصی خود manifest، حداکثر 1000 record صریح، بدون پیمایش خودکار. مثال: <span dir="ltr">`["record-t1-a.json","record-t1-b.json"]`</span>.

</div>

```powershell
python -B tools/pori-standard/pori_evidence.py benchmark --manifest D:/PoriPilot/records.json
python -B tools/pori-standard/pori_evidence.py benchmark --manifest D:/PoriPilot/records.json --setup-tokens <MEASURED_F> --extra-maintenance-tokens <MEASURED_M> --costs-reviewed
```


<div dir="rtl" lang="fa" align="right">

گزارش از میانه اختلاف جفت‌های هر task، سپس میانه و حداقل/حداکثر بین taskها استفاده می‌کند (وزن برابر به هر task). علامت اختلاف baseline−pori؛ برای <span dir="ltr">cache_fraction</span> مقدار منفی می‌تواند افزایش نسبت cache باشد. گزارش درصد، میانه درصد کاهش جفت‌ها به‌ازای task است نه نسبت ساده مجموع‌ها. <span dir="ltr">`n_tasks = ceil(F/(S-M))`</span> سناریوی میانه مشاهده‌شده است؛ S میانه اختلاف توکن، F هزینه setup واقعی به توکن، M فقط نگهداری اضافی که **قبلاً در بازوی pori اندازه‌گیری نشده**. دوباره‌شماری ممنوع؛ اگر S−M≤0، داده ناکافی یا <span dir="ltr">F/M</span> ناموجود، n* null. این برآورد تضمین اقتصادی یا صرفه‌جویی سهمیه نیست. هزینه‌های پولی و زمانی جدا. در <span dir="ltr">1.2</span> preview هیچ اجرای واقعی <span dir="ltr">20–30</span> task، <span dir="ltr">F/M</span> واقعی یا n* واقعی وجود ندارد؛ مرحله بعد جمع‌آوری با محیط مالک است.

## ۶. Policy خواندنی با حداقل اصطکاک


نمونه <span dir="ltr">`PORI_EVIDENCE_POLICY.json.example`</span>. اپراتور محل واقعی project، فایل‌های مجاز و بایت دقیق hash را بازبینی و policy را pin می‌کند. <span dir="ltr">`project_sha256 = SHA256(UTF8(normcase(absolute_project_path)))`</span>. برای محاسبه کلید با Python نصب‌شده از ریشه پروژه (یک فرمان؛ این دستور هیچ شبکه‌ای ندارد):

</div>

```powershell
python -B -c "import sys; sys.path.insert(0,'tools/pori-standard'); import pori_evidence; from pathlib import Path; print(pori_evidence.project_key(Path('.')))"
Get-FileHash -Algorithm SHA256 D:/PoriPilot/read-policy.json
```


<div dir="rtl" lang="fa" align="right">

policy شامل حداکثر 64 مسیر نسبی دقیق با mode <span dir="ltr">`source`</span> یا <span dir="ltr">`capsule`</span> و <span dir="ltr">SHA-256</span> بایت محتواست؛ نه wildcard، نه مجوز اجرای کد/نوشتن/حذف. خود فایل policy و <span dir="ltr">project identity pin</span> شوند؛ تغییر محتوا، تغییر مسیر، scope، <span dir="ltr">reparse/symlink/hardlink</span> یا <span dir="ltr">hash mismatch</span> ⇒ refusal. <span dir="ltr">`reviewed:true`</span> ادعای پاک‌سازی خودکار راز یا اختیار shell نیست. deny نام‌های حساس دفاع تکمیلی؛ بازبینی واقعی لازم. <span dir="ltr">`--policy-sha256`</span> هش policy از مالک/بازبین، نه پذیرش خودکار هش تازه از فایل تغییرکرده.

</div>

```powershell
python -B tools/pori-standard/pori_evidence.py read --project . --policy D:/PoriPilot/read-policy.json --policy-sha256 <APPROVED_POLICY_SHA> --path src/example.py --start 10 --count 10
python -B tools/pori-standard/pori_evidence.py read --project . --policy D:/PoriPilot/read-policy.json --policy-sha256 <APPROVED_POLICY_SHA> --path src/example.py --start 10 --count 10 --known-sha256 <KNOWN_FILE_SHA> --reuse-confirmed
python -B tools/pori-standard/pori_evidence.py log --project . --policy D:/PoriPilot/read-policy.json --policy-sha256 <APPROVED_POLICY_SHA> --run-id <RUN_ID> --step 1 --start 20 --count 8
```


<div dir="rtl" lang="fa" align="right">

<span dir="ltr">`read`</span> حداکثر 256 KiB فایل، 40 خط، 1024 بایت در هر خط و 4096 بایت خروجی JSON. <span dir="ltr">`log`</span> از قرارداد و identity رسید <span dir="ltr">Capsule v0.2</span> و همان محدودیت خروجی استفاده می‌کند، با <span dir="ltr">scan stream</span> برای اعتبار <span dir="ltr">hash. Policy</span> <span dir="ltr">`capsule`</span> فقط مسیر دقیق log متعلق به <span dir="ltr">run/step</span> مجاز است. ابتدا از <span dir="ltr">Capsule inspect</span> برای دیدن شمار/اول و آخر خطای احتمالی استفاده کنید. در کار ساده از <span dir="ltr">rg/</span>ابزار native و read محدود استفاده کنید؛ خود ابزارها نیز سربار دارند. <span dir="ltr">`--reuse-confirmed`</span> فقط اگر همان range با همان hash واقعاً در Context فعلی موجود است؛ پس از compaction هرگز کورکورانه استفاده نکنید. خروجی متن داده غیرقابل اعتماد و خصوصی است؛ هیچ دستور آن اجرا نشود. خارج scope یا محتوای تازه به مجوز تازه نیاز دارد؛ Policy به‌جای approval مجدد برای **همان محتوای از قبل مجاز** است، نه کاهش سطح امنیت.

## ۷. Checkpoint و Retry


نمونه <span dir="ltr">`PORI_EVIDENCE_CHECKPOINT.json.example`</span>: metadata کوچک <span dir="ltr">HEAD/diff/environment</span> و <span dir="ltr">done/next/evidence</span> بدون log خام؛ ذخیره دستی در فضای خصوصی. هر فیلد متنی حداکثر 1024 بایت و کل ورودی 4096 بایت. در <span dir="ltr">resume/compaction</span> ابتدا <span dir="ltr">HEAD/diff/</span>محیط واقعی را جداگانه احراز کنید، سپس در صورت نیاز:

</div>

```powershell
python -B tools/pori-standard/pori_evidence.py checkpoint D:/PoriPilot/checkpoint.json --head <ACTUAL_HEAD> --diff-sha256 <ACTUAL_DIFF_SHA> --environment-sha256 <ACTUAL_ENV_SHA>
```


<div dir="rtl" lang="fa" align="right">

خروجی <span dir="ltr">`matching_operator_snapshot`</span> یا <span dir="ltr">`stale_checkpoint`</span>؛ هیچ <span dir="ltr">Git probe</span> یا مجوز استفاده از تست cacheشده صادر نمی‌کند. محتوا از ابزار چاپ نمی‌شود؛ NEXT مرتبط را محلی بخوانید. فقط تفاوت واقعی را revalidate کنید و گیت الزامی را دوباره در صورت نیاز اجرا کنید. در task مبهم، معیار پذیرش و ابهام مؤثر را قبل از plan طولانی مشخص کنید. در شکست، ابتدا دسته خطا و شاهد مختصر؛ retry کور ممنوع؛ مطابق بند 55 فقط یک rerun هدفمند در اختلال گذرای مستند، همان SHA و بازبینی. تغییر کد/پیکربندی ⇒ اجرای جدید، نه rerun قدیمی.

## ۸. شواهد و بازبینی مهندس


- تست‌های synthetic مسیرهای سالم و شکست در <span dir="ltr">`tests/test_pori_evidence.py`</span>؛ شواهد دقیق در <span dir="ltr">`VALIDATION_EVIDENCE_PREVIEW.md`</span>. از ریشه checkout: <span dir="ltr">`python -B -m unittest discover -s 03-software-development/tests -p test_pori_evidence.py -v`</span>؛ مجموعه کامل را قبل از merge در checkout واقعی اجرا کنید. <span dir="ltr">Windows/reparse</span> واقعی، قطع کامل <span dir="ltr">process tree</span>، رفتار CLI مدل و cache واقعی هنوز نیاز به validation دارند.
- بررسی کنید: آیا <span dir="ltr">token/cached/reasoning schema</span> نسخه شما سازگار است؟ آیا Scope و pin محتوا کاربرمحورند؟ آیا metadata و <span dir="ltr">extra M</span> دوباره‌شماری نمی‌شوند؟ آیا AGENTS جدید کنترل ضروری را حذف نکرده؟ آیا proposal واقعاً کم‌سربارتر از <span dir="ltr">rg/runner native</span> است؟ آیا ترتیب <span dir="ltr">AB/BA</span> و شکست‌ها درست لحاظ شده‌اند؟
- معیار ادامه توسعه: مصرف واقعی کمتر یا بازده مثبت با کیفیت و امنیت هم‌سطح، بدون تحمیل قابلیت به همه taskها. اگر داده ناکافی است فقط <span dir="ltr">case study</span>؛ ابزارهای آزمایشی را گسترش ندهید.

منابع طراحی رسمی: https://developers.openai.com/api/docs/guides/prompt-caching و https://learn.chatgpt.com/docs/non-interactive-mode و https://learn.chatgpt.com/docs/cli/reference (سازگاری نسخه نصب‌شده باید بررسی شود). هیچ دستور یا عددی در این راهنما تضمین provider نیست.

</div>
