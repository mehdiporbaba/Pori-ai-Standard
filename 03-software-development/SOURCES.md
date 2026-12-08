<div dir="rtl" lang="fa" align="right">

# منابع و مبنای طراحی

فهرست منابع مرجع نسخه ۲۰۲۶-۱۲-۰۷؛ سازگاری منابع با نسخه نصب‌شده ابزارها پیش از استفاده بررسی شود.

- <span dir="ltr">[OpenAI — Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)</span>: دستورالعمل کوتاه، لایه‌بندی و سقف خواندن.
- <span dir="ltr">[OpenAI — Build skills](https://learn.chatgpt.com/docs/build-skills)</span>: <span dir="ltr">SKILL.md</span>، metadata و محل <span dir="ltr">.agents/skills</span>.
- <span dir="ltr">[OpenAI — Using skills to accelerate OSS maintenance](https://developers.openai.com/blog/skills-agents-sdk)</span>: نمونه واقعی تیم OpenAI از <span dir="ltr">progressive disclosure</span>، scripts و workflow تکرارپذیر.
- <span dir="ltr">[OpenAI — Rethinking skills and prompts](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)</span>: کاهش زمینه غیرضروری.
- <span dir="ltr">[OpenAI — Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/)</span>: prefix ثابت، caching و compaction؛ جزئیات نسخه‌ها ممکن است تغییر کند.
- <span dir="ltr">[OpenAI — Sample configuration](https://learn.chatgpt.com/docs/config-file/config-sample)</span> و <span dir="ltr">[Reference](https://learn.chatgpt.com/docs/config-file/config-reference)</span>: کلیدهای نمونه اختیاری.
- <span dir="ltr">[OpenAI — Hooks](https://learn.chatgpt.com/docs/hooks)</span>: <span dir="ltr">Stop/Interrupt</span>، <span dir="ltr">review/trust</span> و JSON؛ hook غیرمخرب.
- <span dir="ltr">[Python — subprocess](https://docs.python.org/3.11/library/subprocess.html)</span>: argv، env فرزند و ملاحظات <span dir="ltr">cmd/bat</span>.
- <span dir="ltr">[Python — shutil](https://docs.python.org/3.11/library/shutil.html)</span>: rmtree، محدودیت race و رفتار <span dir="ltr">junction Windows</span>.
- <span dir="ltr">[GitHub — Secure use](https://docs.github.com/en/actions/reference/security/secure-use)</span>: حداقل مجوز و pin رسمی action.
- <span dir="ltr">[actions/checkout v4.2.2](https://github.com/actions/checkout/tree/11bd71901bbe5b1630ceea73d27597364c9af683)</span> و <span dir="ltr">[actions/setup-python v5.6.0](https://github.com/actions/setup-python/tree/a26af69be951a213d495a4c3e4e4022e16d87065)</span>: SHA نمونه CI از ref رسمی بررسی شد.

این منابع روش‌ها را پشتیبانی می‌کنند، نه درصد قطعی کاهش مصرف. نمونه‌های تجربی به‌عنوان benchmark عمومی تضمین‌شده تلقی نمی‌شوند؛ برای هر پروژه معیار واقعی لازم است.

## منابع رسمی CI/CD — بازبینی 2026-12-07

- <span dir="ltr">[GitHub — concurrency](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)</span>: جداسازی گروه و لغو اجراهای منسوخ.
- <span dir="ltr">[GitHub — required status checks](https://docs.github.com/en/actions/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks)</span>: احتیاط <span dir="ltr">path filtering</span> و وضعیت <span dir="ltr">pending/skipped</span>.
- <span dir="ltr">[GitHub — re-run workflows and jobs](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs)</span>: rerun با <span dir="ltr">SHA/ref</span> اصلی؛ نه اثبات اصلاح کامیت جدید.
- <span dir="ltr">[Docker — ImageInspect](https://docs.docker.com/reference/api/engine/version/v1.57/schemas/ImageInspect/)</span> و <span dir="ltr">[registry manifest API](https://docs.docker.com/reference/api/registry/latest/operations/GetImageManifest/)</span>: <span dir="ltr">config ID</span> با <span dir="ltr">digest manifest</span> متفاوت است.
- <span dir="ltr">[Docker — pull by digest](https://docs.docker.com/reference/cli/docker/image/pull/)</span> و <span dir="ltr">[MCR SQL Server tags](https://mcr.microsoft.com/artifact/mar/mssql/server/tags)</span>: pin قابل دریافت، platform و منشأ رسمی. خطاهای <span dir="ltr">config/manifest</span> باید با منشأ معتبر ایمیج و digest بررسی شوند.

</div>
