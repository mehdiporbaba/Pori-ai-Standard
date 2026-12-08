# Pori Evidence-driven Optimization 1.2 — review preview

**وضعیت:** پیش‌نمایش قابل بازبینی روی هسته 1.1.0-rc.1 و Efficiency v0.2. هیچ درصد صرفه‌جویی واقعی و هیچ n* واقعی هنوز اندازه‌گیری نشده است. ابتدا این راهنما را فقط برای پایلوت یا بررسی قابلیت مربوط بخوانید؛ اجرای دائمی و بارگذاری اجباری ممنوع.

## ۱. ترتیب سرمایه‌گذاری

| لایه | اجزا | تصمیم |
|---|---|---|
| هسته پایدار | AGENTS کوتاه، policy مربوط، استاندارد ۶۰ بندی و گیت پذیرش | ضروری؛ کوچک و بدون state متغیر |
| مسیر پایلوت | Capsule موجود، Handoff، Usage و Context Inspector، `pori_evidence.py` و `pori_capture.py` | فقط در ارزیابی انتخابی؛ ابزارهای اولویت‌دار برای سنجش |
| آزمایش اختیاری | Index v0.2، Smart Gate Planner، Adaptive Memory و Doctor | حفظ سازگاری؛ توسعه و استفاده فقط با شاهد بازده؛ ابزار native مانند rg و Git انتخاب نخست در کار ساده |

ابزار تازه یا اسکیل اجباری اضافه نشود مگر پس از اثبات مشکل و بازده. پنج اسکیل، گیت‌ها و تمام کنترل‌های کیفیت قبلی پابرجا هستند. هیچ Hook/Daemon/Proxy/MCP، API یا مدل اضافی و هیچ فعال‌سازی خودکار CI وجود ندارد. نسخه پایه در VERSION تغییر نکرده؛ نام 1.2 نشان‌دهنده مسیر بازبینی این افزونه است، نه انتشار پایدار.

## ۲. Context و Prompt Cache

در هر موج با مدل و مجموعه ابزار مناسب و ثابت، AGENTS و دستورهای دائمی را بدون تاریخ/HEAD/NEXT نگه دارید. state متغیر در فایل محلی یا انتهای پیام تازه؛ فقط بخش لازم و مرتبط خوانده شود. تنظیم واقعی ترتیب Context، cache، compaction و ابزارها تحت اختیار Codex/harness/provider است؛ Pori آن را کنترل یا تضمین نمی‌کند. اگر تغییر مدل/قواعد امنیتی لازم است آن را صرفاً برای حفظ Cache به تعویق نیندازید. پس از compaction تطابق HEAD/diff/محیط و اصل شواهد را بررسی کنید. فقط اگر همان بازه و هش محتوا واقعاً هنوز در context قابل دسترس است بازخوانی را حذف کنید؛ هش برابر خودِ محتوا نیست. هیچ کش پذیرش تست وجود ندارد.

برای پذیرش AGENTS جدید در پروژه موجود، ابتدا diff و merge دستی. سیاست‌های کامل قبلی در `PORI_ENGINEERING_POLICY.md` و برای مخزن مرجع در `REFERENCE_REPOSITORY_POLICY.md` حفظ شده‌اند. bootstrap فایل موجود را overwrite نمی‌کند. بودجه 1024 بایت برای **هر فایل منتخب AGENTS** است، نه سقف تضمین‌شده کل prefix؛ سربار skill metadata، AGENTSهای تو در تو و تنظیمات harness باید جداگانه اندازه‌گیری شوند. هیچ قاعده ضروری به دلیل بودجه حذف نشود.

### Dogfooding محلی

از ریشه مخزن استاندارد، بررسی روی فایل‌های صریحاً منتخب؛ خروجی شمار و بایت، نه محتوای فایل:

```powershell
python -B 03-software-development/tools/pori_evidence.py context-gate --project . --file AGENTS.md --file 03-software-development/templates/AGENTS.md --file 03-software-development/.agents/skills/pori-efficient-development/SKILL.md --file 03-software-development/.agents/skills/pori-context-handoff/SKILL.md --file 03-software-development/.agents/skills/pori-adaptive-memory/SKILL.md --file 03-software-development/.agents/skills/pori-ci-triage/SKILL.md --file 03-software-development/.agents/skills/pori-task-cleanup/SKILL.md
```

خروجی `context_budget_pass` یا `context_budget_fail` (exit 1 برای تجاوز؛ exit 2 برای refusal). نتیجه فعلی در VALIDATION_EVIDENCE_PREVIEW.md ثبت شده است. این یک گیت **محلی اختیاری** در بازبینی نسخه است، نه CI شبکه‌ای یا اجرای اجباری بعد از هر task. `pori_context.py` قبلی برای سازگاری باقی است؛ بودجه پیشنهادی قبلی را با گیت سخت جدید اشتباه نگیرید. شمار بایت معادل توکن و metadata تخمینی معادل بار واقعی harness نیست.

## ۳. ابزارهای جدید و مرز اختیار

`pori_evidence.py` با کتابخانه استاندارد Python و ابزارهای موجود کار می‌کند. مسیرهای `record`, `benchmark`, `context-gate`, `checkpoint`, `read`, `log` فقط خواندنی‌اند؛ audit guard برای مسدودکردن درخواست‌های شبکه/اجرای فرایند در CLI تحلیل، دفاع تکمیلی است و OS sandbox نیست. `pori_capture.py run` استثنای صریح: یک Codex CLI موجود و انتخاب‌شده توسط اپراتور را با argv مشخص اجرا می‌کند؛ خود wrapper مدل/API یا ارسال مستقل ندارد. `finalize` فقط تحلیل محلی است. اجرای واقعی Codex همان ارتباط معمول Codex با مدل را دارد و می‌تواند مطابق config و sandbox آن رفتار کند. هیچ تضمین قطع شبکه در فرایند Codex، فرایند فرزند یا فایل‌سیستم اشتراکی نمی‌دهیم. اگر سیاست داده اجازه نمی‌دهد، `run` را اجرا نکنید.

همه مثال‌های بعد برای ابزار نصب‌شده در `tools/pori-standard/` پروژه مقصد هستند. در checkout مخزن مرجع، از `03-software-development/tools/` استفاده کنید. نیازمندی Python 3.11+؛ Windows واقعی و نصب/فرمان Codex روی آن هنوز احراز نشده‌اند.

## ۴. Measurement first — ثبت صریح داده

### آماده‌سازی قبل از هر پایلوت

- نسخه CLI، مدل، effort، sandbox و محیط یکسان؛ دو checkout ایزوله از یک baseline یکسان. هر اجرا با reset **ایمن به snapshot مستقل قبلی** (نه پاک‌کردن تغییرات کاربر) و معیار پذیرش یکسان شروع شود. اختلاف عمدی فقط intervention مشخص باشد. شرایط cache گرم/سرد را از قبل به‌عنوان stratum تعریف کنید؛ warm/cold اعلام اپراتور است نه شاهد hit واقعی پلتفرم. `unknown` واجد درصد پایلوت نیست.
- task_id و variant غیرحساس؛ `variant` برای هر آزمایش جدا مانند `full`, `capsule`, `handoff`, `read`, `index`, `gate`، در baseline و pori یکسان. `repeat` و `order` شناسه جفت‌اند. `head` از Git، `task_sha256` از بایت دقیق UTF-8 prompt، `agents_sha256` از AGENTS همان arm. `environment_sha256` اثر انگشت محیط/CLI/config/tools (جز تفاوت عمدی درمان)، `initial_state_sha256` اثر انگشت وضعیت پایه و Context اولیه قابل قیاس (جز درمان)، `acceptance_sha256` اثر انگشت قرارداد پذیرش. wrapper فقط هش prompt/AGENTS و فایل اجرایی را واقعاً بررسی می‌کند؛ سایر fingerprintها، نسخه و ترتیب بازبینی اپراتورند، نه کشف خودکار.
- فایل‌های داده را در محل خصوصی واقعی بیرون workspace/مخزن و خارج از sync عمومی نگه دارید. مثال D:/PoriPilot و فایل‌های نمونه را با مسیر واقعی مجاز جایگزین کنید. stdout و stderr خام در Git/prompt قرار نگیرند. برای هر اجرا شناسه جداگانه؛ نسخه‌های قبلی بی‌دلیل پاک نشوند.

نمونه‌های inert در `PORI_EVIDENCE_METADATA.json.example` و `PORI_EVIDENCE_OBSERVATIONS.json.example`. به فایل خصوصی کپی و مقادیر واقعی را وارد کنید؛ `reviewed:true` فقط پس از بازبینی واقعی. مشاهده files_touched، human_interventions، builds، retries، compactions و refusals از شواهد اپراتور ثبت شود؛ اگر قابل مشاهده نیست null، نه صفر حدسی. gate واقعی و acceptance مستقل؛ `pass` با معیار پذیرش از پیش ثبت‌شده، نه صرفاً exit=0. متن فایل یا نام فایل‌های تغییرکرده را به گزارش عمومی وارد نکنید؛ فقط شمار.

### راه A: Capture از Codex CLI موجود (اختیاری)

باینری واقعی و مطمئن Codex (نه `.cmd`، `.bat` یا `.ps1` و نه لینک/reparse)، مسیر prompt UTF-8 و metadata را مشخص کنید. نسخه نصب‌شده و پشتیبانی از `exec --json --sandbox ... --model ... -c model_reasoning_effort=... -` را قبلاً با راهنمای همان CLI احراز کنید. wrapper نیاز به AGENTS واقعی دارد؛ اگر baseline فاقد آن است، راه B را استفاده کنید تا درمان مصنوعی تحمیل نشود. با `Get-FileHash` SHA-256 باینری را بررسی و جایگزین کنید:

```powershell
Get-FileHash -Algorithm SHA256 D:/Path/To/codex.exe
python -B tools/pori-standard/pori_capture.py run --project . --store D:/PoriPilot --executable D:/Path/To/codex.exe --executable-sha256 <64_HEX> --prompt-file D:/PoriPilot/task.txt --metadata D:/PoriPilot/meta.json --approved-codex-run --timeout 3600
```

`<64_HEX>` را قبل از اجرا با هش lowercase واقعی جایگزین کنید. sandbox فقط read-only یا workspace-write، هیچ bypass مجوز، shell، retry، config سراسری یا trust خودکار نیست؛ stdin از prompt بازبینی‌شده. `--approved-codex-run` اجازه همان یک invocation است. runner زمان wall-clock، exit code، وضعیت و SHA stdout را در پوشه جدید `pori-capture-<id>` ثبت می‌کند. metadata، stdout.jsonl و stderr.log خصوصی باقی می‌مانند. خروجی ابزار فقط شمار و شناسه است. Raw capture هنگام نوشتن **سقف سخت دیسک ندارد**؛ محل خصوصی دارای سهمیه و فضای کافی و timeout بررسی‌شده انتخاب کنید؛ تحلیل stdout سقف 256 MiB دارد. timeout/interrupt فقط درباره فرایند مستقیم گزارش می‌شود؛ توقف کل process tree و پاک‌سازی خودکار تضمین نمی‌شود. Capture ناقص/خراب، hash تغییرکرده یا شواهد ناقص قبولی محسوب نمی‌شوند.

بعد از کنترل مستقل کیفیت و تکمیل observations، خروجی JSONL خام را دوباره به مدل ندهید. خروجی کم‌حجم finalize را در فایل JSON UTF-8 مستقل ذخیره کنید:

```powershell
python -B tools/pori-standard/pori_capture.py finalize --folder D:/PoriPilot/pori-capture-<id> --observations D:/PoriPilot/obs.json | Set-Content -Encoding ascii D:/PoriPilot/record-t1-a.json
```

`<id>` را جایگزین کنید؛ stdout باید JSON معتبر باشد و exit code را بررسی کنید. خروجی refusal، record معتبر نیست. `Set-Content -Encoding ascii` برای JSON escape شده خروجی ابزار و جلوگیری از UTF-16 PowerShell مناسب است. هیچ نشست دسکتاپ/TUI/جلسه resumed را خودکار ثبت نمی‌کند.

### راه B: JSONL از اجرای موجود

بدون wrapper و بدون اجرای اضافه مدل، capture کامل یک invocation صریح `codex exec --json` را انتخاب کنید. wall-ms/exit-code واقعی از رسید اجرا؛ اعداد زیر فقط جای‌نگهدار فرمان‌اند، نه داده نمونه قابل انتشار. metadata و observations باید واقعی باشند.

```powershell
python -B tools/pori-standard/pori_evidence.py record --capture D:/PoriPilot/existing.jsonl --metadata D:/PoriPilot/meta.json --observations D:/PoriPilot/obs.json --wall-ms <REAL_MS> --exit-code <REAL_EXIT> | Set-Content -Encoding ascii D:/PoriPilot/record-t1-a.json
```

`pori_usage.report` شمارها و SHA بایت‌های Capture را در همان گذر stream می‌گیرد؛ schema قبلی خروجی بدون hash تغییر نکرده. Parser تک turn است؛ Capture چند turn یا ناقص را حدس نمی‌زند. input شامل cached input و output شامل reasoning در صورت ارائه این سنجه‌هاست؛ دوباره جمع نمی‌شوند. `total_tokens=input+output`، `uncached=input-cached` و `cache_fraction=cached/input`؛ cache write/Reasoning ناموجود null. آمار اجرا/تعداد فایل/Refusal اپراتور مستقل؛ هزینه API، سهمیه اشتراک و قیمت cached از این داده استنتاج نمی‌شوند. Capture hash تکراری یا بازوی تکراری رد می‌شود، اما hash و attestation اثبات خودکار صحت همه داده‌های کاربر یا عدم دستکاری نیستند.

## ۵. پروتکل پایلوت و n*

ابتدا چند جفت جهت‌دار برای اشکال‌زدایی، سپس **20 تا 30 task متمایز** با هر سه نوع small/module/milestone، در هر stratum و variant جدا. برای هر task حداقل دو جفت baseline/pori با ترتیب AB و BA؛ یعنی حداقل 80 تا 120 invocation اگر دو تکرار جفتی برای 20 تا 30 task انجام شود. تعداد را قبل از اجرا با بودجه و ریسک تعیین کنید؛ هزینه پایلوت خود بخشی از ارزیابی است. از taskهای شکست‌خورده گزارش بگیرید؛ حذف cherry-picked ممنوع. به یک جفت برچسب case study بدهید، نه درصد عمومی. ابزار `benchmark` metadata جفت‌ها، stratum مدل/effort/CLI/sandbox/environment/cache/source و تکرار هر task را بررسی می‌کند. کیفیت `pass/fail/unknown/incomplete` و موارد رد/ناقص جدا دیده می‌شوند؛ وجود ردشدگی، stratum ناهمگون یا تعداد/تکرار ناکافی وضعیت `case_study_only` می‌دهد، درصد و n* معتبر منتشر نمی‌شود.

فایل manifest JSON به شکل آرایه مسیرهای نسبی از پوشه خصوصی خود manifest، حداکثر 1000 record صریح، بدون پیمایش خودکار. مثال: `["record-t1-a.json","record-t1-b.json"]`.

```powershell
python -B tools/pori-standard/pori_evidence.py benchmark --manifest D:/PoriPilot/records.json
python -B tools/pori-standard/pori_evidence.py benchmark --manifest D:/PoriPilot/records.json --setup-tokens <MEASURED_F> --extra-maintenance-tokens <MEASURED_M> --costs-reviewed
```

گزارش از میانه اختلاف جفت‌های هر task، سپس میانه و حداقل/حداکثر بین taskها استفاده می‌کند (وزن برابر به هر task). علامت اختلاف baseline−pori؛ برای cache_fraction مقدار منفی می‌تواند افزایش نسبت cache باشد. گزارش درصد، میانه درصد کاهش جفت‌ها به‌ازای task است نه نسبت ساده مجموع‌ها. `n_tasks = ceil(F/(S-M))` سناریوی میانه مشاهده‌شده است؛ S میانه اختلاف توکن، F هزینه setup واقعی به توکن، M فقط نگهداری اضافی که **قبلاً در بازوی pori اندازه‌گیری نشده**. دوباره‌شماری ممنوع؛ اگر S−M≤0، داده ناکافی یا F/M ناموجود، n* null. این برآورد تضمین اقتصادی یا صرفه‌جویی سهمیه نیست. هزینه‌های پولی و زمانی جدا. در 1.2 preview هیچ اجرای واقعی 20–30 task، F/M واقعی یا n* واقعی وجود ندارد؛ مرحله بعد جمع‌آوری با محیط مالک است.

## ۶. Policy خواندنی با حداقل اصطکاک

نمونه `PORI_EVIDENCE_POLICY.json.example`. اپراتور محل واقعی project، فایل‌های مجاز و بایت دقیق hash را بازبینی و policy را pin می‌کند. `project_sha256 = SHA256(UTF8(normcase(absolute_project_path)))`. برای محاسبه کلید با Python نصب‌شده از ریشه پروژه (یک فرمان؛ این دستور هیچ شبکه‌ای ندارد):

```powershell
python -B -c "import sys; sys.path.insert(0,'tools/pori-standard'); import pori_evidence; from pathlib import Path; print(pori_evidence.project_key(Path('.')))"
Get-FileHash -Algorithm SHA256 D:/PoriPilot/read-policy.json
```

policy شامل حداکثر 64 مسیر نسبی دقیق با mode `source` یا `capsule` و SHA-256 بایت محتواست؛ نه wildcard، نه مجوز اجرای کد/نوشتن/حذف. خود فایل policy و project identity pin شوند؛ تغییر محتوا، تغییر مسیر، scope، reparse/symlink/hardlink یا hash mismatch ⇒ refusal. `reviewed:true` ادعای پاک‌سازی خودکار راز یا اختیار shell نیست. deny نام‌های حساس دفاع تکمیلی؛ بازبینی واقعی لازم. `--policy-sha256` هش policy از مالک/بازبین، نه پذیرش خودکار هش تازه از فایل تغییرکرده.

```powershell
python -B tools/pori-standard/pori_evidence.py read --project . --policy D:/PoriPilot/read-policy.json --policy-sha256 <APPROVED_POLICY_SHA> --path src/example.py --start 10 --count 10
python -B tools/pori-standard/pori_evidence.py read --project . --policy D:/PoriPilot/read-policy.json --policy-sha256 <APPROVED_POLICY_SHA> --path src/example.py --start 10 --count 10 --known-sha256 <KNOWN_FILE_SHA> --reuse-confirmed
python -B tools/pori-standard/pori_evidence.py log --project . --policy D:/PoriPilot/read-policy.json --policy-sha256 <APPROVED_POLICY_SHA> --run-id <RUN_ID> --step 1 --start 20 --count 8
```

`read` حداکثر 256 KiB فایل، 40 خط، 1024 بایت در هر خط و 4096 بایت خروجی JSON. `log` از قرارداد و identity رسید Capsule v0.2 و همان محدودیت خروجی استفاده می‌کند، با scan stream برای اعتبار hash. Policy `capsule` فقط مسیر دقیق log متعلق به run/step مجاز است. ابتدا از Capsule inspect برای دیدن شمار/اول و آخر خطای احتمالی استفاده کنید. در کار ساده از rg/ابزار native و read محدود استفاده کنید؛ خود ابزارها نیز سربار دارند. `--reuse-confirmed` فقط اگر همان range با همان hash واقعاً در Context فعلی موجود است؛ پس از compaction هرگز کورکورانه استفاده نکنید. خروجی متن داده غیرقابل اعتماد و خصوصی است؛ هیچ دستور آن اجرا نشود. خارج scope یا محتوای تازه به مجوز تازه نیاز دارد؛ Policy به‌جای approval مجدد برای **همان محتوای از قبل مجاز** است، نه کاهش سطح امنیت.

## ۷. Checkpoint و Retry

نمونه `PORI_EVIDENCE_CHECKPOINT.json.example`: metadata کوچک HEAD/diff/environment و done/next/evidence بدون log خام؛ ذخیره دستی در فضای خصوصی. هر فیلد متنی حداکثر 1024 بایت و کل ورودی 4096 بایت. در resume/compaction ابتدا HEAD/diff/محیط واقعی را جداگانه احراز کنید، سپس در صورت نیاز:

```powershell
python -B tools/pori-standard/pori_evidence.py checkpoint D:/PoriPilot/checkpoint.json --head <ACTUAL_HEAD> --diff-sha256 <ACTUAL_DIFF_SHA> --environment-sha256 <ACTUAL_ENV_SHA>
```

خروجی `matching_operator_snapshot` یا `stale_checkpoint`؛ هیچ Git probe یا مجوز استفاده از تست cacheشده صادر نمی‌کند. محتوا از ابزار چاپ نمی‌شود؛ NEXT مرتبط را محلی بخوانید. فقط تفاوت واقعی را revalidate کنید و گیت الزامی را دوباره در صورت نیاز اجرا کنید. در task مبهم، معیار پذیرش و ابهام مؤثر را قبل از plan طولانی مشخص کنید. در شکست، ابتدا دسته خطا و شاهد مختصر؛ retry کور ممنوع؛ مطابق بند 55 فقط یک rerun هدفمند در اختلال گذرای مستند، همان SHA و بازبینی. تغییر کد/پیکربندی ⇒ اجرای جدید، نه rerun قدیمی.

## ۸. شواهد و بازبینی مهندس

- تست‌های synthetic مسیرهای سالم و شکست در `tests/test_pori_evidence.py`؛ شواهد دقیق در `VALIDATION_EVIDENCE_PREVIEW.md`. از ریشه checkout: `python -B -m unittest discover -s 03-software-development/tests -p test_pori_evidence.py -v`؛ مجموعه کامل را قبل از merge در checkout واقعی اجرا کنید. Windows/reparse واقعی، قطع کامل process tree، رفتار CLI مدل و cache واقعی هنوز نیاز به validation دارند.
- بررسی کنید: آیا token/cached/reasoning schema نسخه شما سازگار است؟ آیا Scope و pin محتوا کاربرمحورند؟ آیا metadata و extra M دوباره‌شماری نمی‌شوند؟ آیا AGENTS جدید کنترل ضروری را حذف نکرده؟ آیا proposal واقعاً کم‌سربارتر از rg/runner native است؟ آیا ترتیب AB/BA و شکست‌ها درست لحاظ شده‌اند؟
- معیار ادامه توسعه: مصرف واقعی کمتر یا بازده مثبت با کیفیت و امنیت هم‌سطح، بدون تحمیل قابلیت به همه taskها. اگر داده ناکافی است فقط case study؛ ابزارهای آزمایشی را گسترش ندهید.

منابع طراحی رسمی: https://developers.openai.com/api/docs/guides/prompt-caching و https://learn.chatgpt.com/docs/non-interactive-mode و https://learn.chatgpt.com/docs/cli/reference (سازگاری نسخه نصب‌شده باید بررسی شود). هیچ دستور یا عددی در این راهنما تضمین provider نیست.
