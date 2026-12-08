<div dir="rtl" lang="fa" align="right">

# پوشش ۶۰ بند استاندارد

جدول، الزام را به ابزار/الگو پیوند می‌دهد؛ وجود فایل معادل اجرای موفق در پروژه مقصد نیست.

| بند | نمونه / محل اجرا |
|---|---|
| <span dir="ltr">01–05</span> | <span dir="ltr">START_NEW_PROJECT</span>، <span dir="ltr">ADOPT_EXISTING_PROJECT</span>، <span dir="ltr">templates/PROJECT_BRIEF</span>، ARCHITECTURE، DECISIONS، SECURITY، ROADMAP، AGENTS، ابزار bootstrap |
| <span dir="ltr">06–10</span> | <span dir="ltr">templates/TEST_GATES</span>، <span dir="ltr">BUILD_RECEIPT</span>، <span dir="ltr">RELEASE_CHECKLIST</span>، <span dir="ltr">gates.json.example</span>، <span dir="ltr">examples/profiles</span> و <span dir="ltr">tools/pori_gate.py</span> |
| 11–14 | tools/pori_run.py (UUID، root/run marker، manifest، child env)، skill cleanup |
| <span dir="ltr">15–18</span> | <span dir="ltr">TOOLS.fa.md</span>، <span dir="ltr">run wrapper finally</span>، <span dir="ltr">artifact preserve/keep</span>، نمونه <span dir="ltr">Codex hooks</span> و <span dir="ltr">stop_hook.py</span> |
| <span dir="ltr">19–21</span> | <span dir="ltr">checked/identity/size_tree</span>، <span dir="ltr">inventory read-only</span>، تست مسیر نامرتبط، لینک، marker و overlap |
| <span dir="ltr">22–24</span> | <span dir="ltr">--keep/--preserve</span>، <span dir="ltr">receipt schema</span>، سنجه C و آزمون‌های runner؛ <span dir="ltr">Windows/hard kill</span> به آزمون محیط مقصد نیاز دارد |
| <span dir="ltr">25–29</span> | AGENTS، <span dir="ltr">CURRENT_STATE</span>، <span dir="ltr">skill efficient-development</span>، SECURITY و اسناد اولیه |
| <span dir="ltr">30–32</span> | <span dir="ltr">step log/receipt</span>، <span dir="ltr">TASK_REPORT</span>، <span dir="ltr">CURRENT_STATE</span> و <span dir="ltr">gate runner</span> |
| 33–35 | RUN_STATE، skill context-handoff، prompts/RESUME.fa.md |
| <span dir="ltr">36–38</span> | <span dir="ltr">examples/codex/config.toml.example</span>، SOURCES و <span dir="ltr">measurement plan</span>؛ تنظیم اختیاری و benchmark |
| <span dir="ltr">39–43</span> | سه Skill با metadata و references، tools، SECURITY و بازبینی ابزار ثالث؛ افزونه اختیاری <span dir="ltr">pori-adaptive-memory</span> برای درس تأییدشده، بازیابی گزینشی و ادغام بررسی‌شده (بدون افزودن بند اجباری) |
| 44–46 | templates/metrics.csv، schemas/metrics.schema.json، run-receipt، examples/measurement-plan، TASK_REPORT |
| <span dir="ltr">47–48</span> | profiles غیرفعال، <span dir="ltr">start/adopt prompts</span>، ROADMAP و <span dir="ltr">RELEASE_CHECKLIST</span> |
| <span dir="ltr">49–53</span> | <span dir="ltr">CI_CD_STANDARD</span>، <span dir="ltr">templates/CI_POLICY</span>، <span dir="ltr">examples/ci/development-checks.yml.example</span>، پیش‌بررسی و کنترل هویت |
| <span dir="ltr">54–58</span> | <span dir="ltr">templates/CI_FAILURE_REPORT</span>، <span dir="ltr">schemas/ci-receipt.schema.json</span>، <span dir="ltr">tools/ci_triage.py</span> و <span dir="ltr">tests/test_ci_triage.py</span> |
| <span dir="ltr">59–60</span> | <span dir="ltr">skill pori-ci-triage</span>، <span dir="ltr">templates/ci-metrics.csv</span> و گزارش task با شاهد |


پیش از پذیرش در مقصد: همه فرمان‌ها با stack واقعی تطبیق، ابزار تست شود، gitignore و ACL بررسی، تست‌های حوزه حساس و پذیرش مستقل محفوظ، موارد <span dir="ltr">skip/unknown</span> ثبت شوند.

</div>
