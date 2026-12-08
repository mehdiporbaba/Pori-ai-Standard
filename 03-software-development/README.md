# استاندارد مهندسی نرم‌افزار Pori AI — نسخه 1.1.0-rc.1

هدف: توسعهٔ پیوسته، کم‌هزینه و قابل‌ردیابی با Codex؛ پاک‌سازی فایل‌های موقت پس از هر اجرای قابل احراز، بدون کاهش صحت، امنیت و پذیرش.

## مسیر استفاده
- پروژه تازه: [START_NEW_PROJECT.fa.md](START_NEW_PROJECT.fa.md)
- پروژه موجود: [ADOPT_EXISTING_PROJECT.fa.md](ADOPT_EXISTING_PROJECT.fa.md)
- الزامات ۶۰‌بندی: [STANDARD.fa.md](STANDARD.fa.md)، [جدول پوشش](TRACEABILITY.md)
- الگوهای واقعی: [templates/](templates/)؛ چهار اسکیل پایه و اسکیل تکمیلی اختیاری در [.agents/skills/](.agents/skills/)
- [pori-adaptive-memory](.agents/skills/pori-adaptive-memory/README.fa.md): فقط برای خطا/تجربه ارزشمند، بازیابی دقیق و Distillation؛ بدون خواندن اجباری یا ثبت حافظه بعد از هر Task.
- ابزارها: [tools/](tools/)؛ [راهنمای اجرا](TOOLS.fa.md)؛ [tests/](tests/)
- پیکربندی‌های غیرفعال: [examples/](examples/)؛ [قرارداد شواهد](schemas/)
- [استاندارد CI/CD](CI_CD_STANDARD.fa.md)، [راهنمای ارتقا](UPGRADE_FROM_1.0.fa.md) و [ابزار تحلیل رسید](tools/ci_triage.py)
- [منابع و محدودیت‌ها](SOURCES.md) · [شواهد آزمون](VALIDATION.md)

فقط قسمت مرتبط را بخوان. استاندارد در پروژه مقصد با نسخه مشخص پذیرفته شود؛ اجرای خودکار همهٔ اسکیل‌ها، نصب پلاگین خارجی، تنظیم سراسری Codex یا انتشار خودکار مجاز نیست. نسخه 1.1.0-rc.1 مرجع آغاز است، نه تضمین کاهش توکن یا مجوز محصول حساس. روی Windows ابتدا با داده ساختگی و محیط واقعی مقصد آزموده شود.

## افزونهٔ اختیاری v0.1 (preview)
[Capsule / Index / Doctor](templates/PORI_LOCAL_TOOLS.md): CLIهای مستقل، بدون مدل/API یا وابستگی خارجی، فقط با فراخوانی صریح. bootstrap صرفاً فایل‌ها را در صورت نبود کپی می‌کند؛ هیچ اجرای خودکار یا تغییر AGENTS/Hook/CI لازم نیست. نسخهٔ پایه و الزامات آن بدون تغییر باقی مانده‌اند.

## افزونهٔ اختیاری Efficiency Preview v0.2
[راهنمای پنج ابزار محلی](templates/PORI_EFFICIENCY_PREVIEW.fa.md) و [شواهد آزمون](VALIDATION_EFFICIENCY_PREVIEW.md). فقط با فراخوانی صریح؛ ابزارهای v0.1، پنج اسکیل، ۶۰ بند و گیت‌های پذیرش تغییر نمی‌کنند. Gate Planner صرفاً توصیه می‌کند و تست را حذف نمی‌کند. هیچ فعال‌سازی خودکار یا ادعای کاهش اندازه‌گیری‌شده وجود ندارد.

## Evidence-driven Optimization 1.2 (review preview)

[راهنمای اندازه‌گیری، Context، Policy و Checkpoint](templates/PORI_EVIDENCE_PREVIEW.fa.md) · [شواهد و محدودیت‌ها](VALIDATION_EVIDENCE_PREVIEW.md). ۶۰ بند با شماره‌های قبلی و کنترل‌های پذیرش حفظ شده‌اند؛ چند بند برای prefix ثابت، بازخوانی، اندازه‌گیری و ایمنی دقیق‌تر شده‌اند. نسخه سازگاری هسته 1.1.0-rc.1 است. AGENTS کوچک و policy کامل جداست. فقط پایلوت صریح و گیت محلی؛ هیچ اجرای اجباری یا اضافه مدل/API، CI، Hook یا تنظیم سراسری. Index و Gate Planner و ابزارهای آزمایشی فقط در صورت اثبات نیاز. داده واقعی Codex و n* هنوز احراز نشده‌اند.

## مجوز و انتساب

Pori AI Standard — Mehdi Porbaba (@mehdiporbaba). متن [Apache-2.0](../LICENSE) و [NOTICE](../NOTICE) را در بازتوزیع آثار مشمول مجوز مطابق بند ۴ حفظ کنید. مجوز به محتوای خصوصی، تاریخی حذف‌شده یا آثار ثالث تسری نمی‌یابد. هنگام انتقال مستقل یک اسکیل یا مجموعه‌ای از ابزارها، اعلامیه‌های مربوط را نیز همراه آن نگه دارید.

## Contact & support | ارتباط با پدیدآورنده

**Mehdi Porbaba — Pori AI Standard**

- Official website / وب‌سایت رسمی: [baranai.ir](https://baranai.ir)
- Telegram / تلگرام: [@porbaba](https://t.me/porbaba)
- Source and issue tracker: [Pori-ai-Standard](https://github.com/mehdiporbaba/Pori-ai-Standard)

When reporting a problem, include only a sanitized description, relevant version, and reproducible synthetic example. Do not send credentials, private source, personal data or raw production logs. These are optional contact channels; the tools do not contact them automatically.
