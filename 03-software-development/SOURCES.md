# منابع و مبنای طراحی
فهرست منابع مرجع نسخه ۲۰۲۶-۱۲-۰۷؛ سازگاری منابع با نسخه نصب‌شده ابزارها پیش از استفاده بررسی شود.

- [OpenAI — Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md): دستورالعمل کوتاه، لایه‌بندی و سقف خواندن.
- [OpenAI — Build skills](https://learn.chatgpt.com/docs/build-skills): SKILL.md، metadata و محل .agents/skills.
- [OpenAI — Using skills to accelerate OSS maintenance](https://developers.openai.com/blog/skills-agents-sdk): نمونه واقعی تیم OpenAI از progressive disclosure، scripts و workflow تکرارپذیر.
- [OpenAI — Rethinking skills and prompts](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra): کاهش زمینه غیرضروری.
- [OpenAI — Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/): prefix ثابت، caching و compaction؛ جزئیات نسخه‌ها ممکن است تغییر کند.
- [OpenAI — Sample configuration](https://learn.chatgpt.com/docs/config-file/config-sample) و [Reference](https://learn.chatgpt.com/docs/config-file/config-reference): کلیدهای نمونه اختیاری.
- [OpenAI — Hooks](https://learn.chatgpt.com/docs/hooks): Stop/Interrupt، review/trust و JSON؛ hook غیرمخرب.
- [Python — subprocess](https://docs.python.org/3.11/library/subprocess.html): argv، env فرزند و ملاحظات cmd/bat.
- [Python — shutil](https://docs.python.org/3.11/library/shutil.html): rmtree، محدودیت race و رفتار junction Windows.
- [GitHub — Secure use](https://docs.github.com/en/actions/reference/security/secure-use): حداقل مجوز و pin رسمی action.
- [actions/checkout v4.2.2](https://github.com/actions/checkout/tree/11bd71901bbe5b1630ceea73d27597364c9af683) و [actions/setup-python v5.6.0](https://github.com/actions/setup-python/tree/a26af69be951a213d495a4c3e4e4022e16d87065): SHA نمونه CI از ref رسمی بررسی شد.

این منابع روش‌ها را پشتیبانی می‌کنند، نه درصد قطعی کاهش مصرف. نمونه‌های تجربی به عنوان benchmark عمومی تضمین‌شده تلقی نمی‌شوند؛ برای هر پروژه معیار واقعی لازم است.

## منابع رسمی CI/CD — بازبینی 2026-12-07
- [GitHub — concurrency](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax): جداسازی گروه و لغو اجراهای منسوخ.
- [GitHub — required status checks](https://docs.github.com/en/actions/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks): احتیاط path filtering و وضعیت pending/skipped.
- [GitHub — re-run workflows and jobs](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs): rerun با SHA/ref اصلی؛ نه اثبات اصلاح کامیت جدید.
- [Docker — ImageInspect](https://docs.docker.com/reference/api/engine/version/v1.57/schemas/ImageInspect/) و [registry manifest API](https://docs.docker.com/reference/api/registry/latest/operations/GetImageManifest/): config ID با digest manifest متفاوت است.
- [Docker — pull by digest](https://docs.docker.com/reference/cli/docker/image/pull/) و [MCR SQL Server tags](https://mcr.microsoft.com/artifact/mar/mssql/server/tags): pin قابل دریافت، platform و منشأ رسمی. خطاهای config/manifest باید با منشأ معتبر ایمیج و digest بررسی شوند.
