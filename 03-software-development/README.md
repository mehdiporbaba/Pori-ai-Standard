<div dir="rtl" lang="fa" align="right">

# استاندارد مهندسی نرم‌افزار Pori AI — نسخه 1.1.0-rc.1


هدف: توسعهٔ پیوسته، کم‌هزینه و قابل‌ردیابی با Codex؛ پاک‌سازی فایل‌های موقت پس از هر اجرای قابل احراز، بدون کاهش صحت، امنیت و پذیرش.

## مسیر استفاده

- پروژه تازه: <span dir="ltr">[START_NEW_PROJECT.fa.md](START_NEW_PROJECT.fa.md)</span>
- پروژه موجود: <span dir="ltr">[ADOPT_EXISTING_PROJECT.fa.md](ADOPT_EXISTING_PROJECT.fa.md)</span>
- الزامات ۶۰‌بندی: <span dir="ltr">[STANDARD.fa.md](STANDARD.fa.md)</span>، [جدول پوشش](TRACEABILITY.md)
- الگوهای واقعی: <span dir="ltr">[templates/](templates/)</span>؛ چهار اسکیل پایه و اسکیل تکمیلی اختیاری در <span dir="ltr">[.agents/skills/](.agents/skills/)</span>
- <span dir="ltr">[pori-adaptive-memory](.agents/skills/pori-adaptive-memory/README.fa.md)</span>: فقط برای خطا/تجربه ارزشمند، بازیابی دقیق و Distillation؛ بدون خواندن اجباری یا ثبت حافظه بعد از هر Task.
- ابزارها: <span dir="ltr">[tools/](tools/)</span>؛ [راهنمای اجرا](TOOLS.fa.md)؛ <span dir="ltr">[tests/](tests/)</span>
- پیکربندی‌های غیرفعال: <span dir="ltr">[examples/](examples/)</span>؛ [قرارداد شواهد](schemas/)
- [استاندارد CI/CD](CI_CD_STANDARD.fa.md)، [راهنمای ارتقا](UPGRADE_FROM_1.0.fa.md) و [ابزار تحلیل رسید](tools/ci_triage.py)
- [منابع و محدودیت‌ها](SOURCES.md) · [شواهد آزمون](VALIDATION.md)

فقط قسمت مرتبط را بخوان. استاندارد در پروژه مقصد با نسخه مشخص پذیرفته شود؛ اجرای خودکار همهٔ اسکیل‌ها، نصب پلاگین خارجی، تنظیم سراسری Codex یا انتشار خودکار مجاز نیست. نسخه <span dir="ltr">1.1.0-rc.1</span> مرجع آغاز است، نه تضمین کاهش توکن یا مجوز محصول حساس. روی Windows ابتدا با داده ساختگی و محیط واقعی مقصد آزموده شود.

## افزونهٔ اختیاری v0.1 (preview)

<span dir="ltr">[Capsule / Index / Doctor](templates/PORI_LOCAL_TOOLS.md)</span>: CLIهای مستقل، بدون مدل/API یا وابستگی خارجی، فقط با فراخوانی صریح. bootstrap صرفاً فایل‌ها را در صورت نبود کپی می‌کند؛ هیچ اجرای خودکار یا تغییر <span dir="ltr">AGENTS/Hook/CI</span> لازم نیست. نسخهٔ پایه و الزامات آن بدون تغییر باقی مانده‌اند.

## افزونهٔ اختیاری Efficiency Preview v0.2

[راهنمای پنج ابزار محلی](templates/PORI_EFFICIENCY_PREVIEW.fa.md) و [شواهد آزمون](VALIDATION_EFFICIENCY_PREVIEW.md). فقط با فراخوانی صریح؛ ابزارهای <span dir="ltr">v0.1</span>، پنج اسکیل، ۶۰ بند و گیت‌های پذیرش تغییر نمی‌کنند. <span dir="ltr">Gate Planner</span> صرفاً توصیه می‌کند و تست را حذف نمی‌کند. هیچ فعال‌سازی خودکار یا ادعای کاهش اندازه‌گیری‌شده وجود ندارد.

</div>

## Evidence-driven Optimization 1.2 (review preview)


<div dir="rtl" lang="fa" align="right">

[راهنمای اندازه‌گیری، Context، Policy و Checkpoint](templates/PORI_EVIDENCE_PREVIEW.fa.md) · [شواهد و محدودیت‌ها](VALIDATION_EVIDENCE_PREVIEW.md). ۶۰ بند با شماره‌های قبلی و کنترل‌های پذیرش حفظ شده‌اند؛ چند بند برای prefix ثابت، بازخوانی، اندازه‌گیری و ایمنی دقیق‌تر شده‌اند. نسخه سازگاری هسته <span dir="ltr">1.1.0-rc.1</span> است. AGENTS کوچک و policy کامل جداست. فقط پایلوت صریح و گیت محلی؛ هیچ اجرای اجباری یا اضافه مدل/API، CI، Hook یا تنظیم سراسری. Index و <span dir="ltr">Gate Planner</span> و ابزارهای آزمایشی فقط در صورت اثبات نیاز. داده واقعی Codex و n* هنوز احراز نشده‌اند.

## مجوز و انتساب


<span dir="ltr">Pori AI Standard</span> — <span dir="ltr">Mehdi Porbaba</span> (@mehdiporbaba). متن <span dir="ltr">[Apache-2.0](../LICENSE)</span> و <span dir="ltr">[NOTICE](../NOTICE)</span> را در بازتوزیع آثار مشمول مجوز مطابق بند ۴ حفظ کنید. مجوز به محتوای خصوصی، تاریخی حذف‌شده یا آثار ثالث تسری نمی‌یابد. هنگام انتقال مستقل یک اسکیل یا مجموعه‌ای از ابزارها، اعلامیه‌های مربوط را نیز همراه آن نگه دارید.

## Contact & support | ارتباط با پدیدآورنده


</div>

**Mehdi Porbaba — Pori AI Standard**

<div dir="rtl" lang="fa" align="right">

- <span dir="ltr">Official website</span> / وب‌سایت رسمی: <span dir="ltr">[baranai.ir](https://baranai.ir)</span>
- Telegram / تلگرام: <span dir="ltr">[@porbaba](https://t.me/porbaba)</span>
- Source and issue tracker: [Pori-ai-Standard](https://github.com/mehdiporbaba/Pori-ai-Standard)

</div>

When reporting a problem, include only a sanitized description, relevant version, and reproducible synthetic example. Do not send credentials, private source, personal data or raw production logs. These are optional contact channels; the tools do not contact them automatically.
