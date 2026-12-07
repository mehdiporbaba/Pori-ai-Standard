# پوشش ۶۰ بند استاندارد
جدول، الزام را به ابزار/الگو پیوند می‌دهد؛ وجود فایل معادل اجرای موفق در پروژه مقصد نیست.

| بند | نمونه / محل اجرا |
|---|---|
| 01–05 | START_NEW_PROJECT، ADOPT_EXISTING_PROJECT، templates/PROJECT_BRIEF، ARCHITECTURE، DECISIONS، SECURITY، ROADMAP، AGENTS، ابزار bootstrap |
| 06–10 | templates/TEST_GATES، BUILD_RECEIPT، RELEASE_CHECKLIST، gates.json.example، examples/profiles و tools/pori_gate.py |
| 11–14 | tools/pori_run.py (UUID، root/run marker، manifest، child env)، skill cleanup |
| 15–18 | TOOLS.fa.md، run wrapper finally، artifact preserve/keep، نمونه Codex hooks و stop_hook.py |
| 19–21 | checked/identity/size_tree، inventory read-only، تست مسیر نامرتبط، لینک، marker و overlap |
| 22–24 | --keep/--preserve، receipt schema، سنجه C و آزمون‌های runner؛ Windows/hard kill به آزمون محیط مقصد نیاز دارد |
| 25–29 | AGENTS، CURRENT_STATE، skill efficient-development، SECURITY و اسناد اولیه |
| 30–32 | step log/receipt، TASK_REPORT، CURRENT_STATE و gate runner |
| 33–35 | RUN_STATE، skill context-handoff، prompts/RESUME.fa.md |
| 36–38 | examples/codex/config.toml.example، SOURCES و measurement plan؛ تنظیم اختیاری و benchmark |
| 39–43 | سه Skill با metadata و references، tools، SECURITY و بازبینی ابزار ثالث؛ افزونه اختیاری pori-adaptive-memory برای درس تأییدشده، بازیابی گزینشی و ادغام بررسی‌شده (بدون افزودن بند اجباری) |
| 44–46 | templates/metrics.csv، schemas/metrics.schema.json، run-receipt، examples/measurement-plan، TASK_REPORT |
| 47–48 | profiles غیرفعال، start/adopt prompts، ROADMAP و RELEASE_CHECKLIST |
| 49–53 | CI_CD_STANDARD، templates/CI_POLICY، examples/ci/development-checks.yml.example، پیش‌بررسی و کنترل هویت |
| 54–58 | templates/CI_FAILURE_REPORT، schemas/ci-receipt.schema.json، tools/ci_triage.py و tests/test_ci_triage.py |
| 59–60 | skill pori-ci-triage، templates/ci-metrics.csv و گزارش task با شاهد |

پیش از پذیرش در مقصد: همه فرمان‌ها با stack واقعی تطبیق، ابزار تست شود، gitignore و ACL بررسی، تست‌های حوزه حساس و پذیرش مستقل محفوظ، موارد skip/unknown ثبت شوند.
