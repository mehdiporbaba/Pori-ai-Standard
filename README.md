# Pori AI Standard

**My Choice Your Goals**

> **Created and maintained by [Mehdi Porbaba (@mehdiporbaba)](https://github.com/mehdiporbaba).**
>
> **License:** [Apache License 2.0](LICENSE) · [Copyright and attribution notice](NOTICE)

استاندارد توسعه نرم‌افزار، مدیریت پروژه‌های مبتنی بر هوش مصنوعی و کاهش خطاها و هزینه‌های توسعه.

## استاندارد توسعه

- [راهنمای استاندارد توسعه نرم‌افزار](03-software-development/README.md)
- [قواعد ۶۰ بندی](03-software-development/STANDARD.fa.md)
- [شروع پروژه جدید](03-software-development/START_NEW_PROJECT.fa.md) و [پذیرش در پروژه موجود](03-software-development/ADOPT_EXISTING_PROJECT.fa.md)
- [الگوها](03-software-development/templates/)، [اسکیل‌ها](03-software-development/.agents/skills/) و [راهنمای ابزارها](03-software-development/TOOLS.fa.md)
- [استاندارد CI/CD](03-software-development/CI_CD_STANDARD.fa.md)، [راهنمای ارتقا](03-software-development/UPGRADE_FROM_1.0.fa.md)
- [حافظه تطبیقی مهندسی](03-software-development/.agents/skills/pori-adaptive-memory/README.fa.md)
- [شواهد آزمون و محدودیت‌ها](03-software-development/VALIDATION.md) و [منابع](03-software-development/SOURCES.md)

فقط بخش مرتبط با کار را بخوانید؛ نصب ابزارها ابتدا با dry-run و بازبینی تغییرات موجود انجام شود. نمونه‌های CI و Hook به‌صورت خودکار فعال نمی‌شوند. هیچ آزمون انجام‌نشده یا صرفه‌جویی اندازه‌گیری‌نشده را موفق گزارش نکنید.

## ابزارهای محلی اختیاری v0.1 (preview)

[Capsule، Index و Doctor](03-software-development/templates/PORI_LOCAL_TOOLS.md) — ابزارهای Python 3.11+ برای مشاهدهٔ محدود لاگ، ناوبری هدفمند کد و تشخیص خواندنی محیط. بدون مدل/API اضافی، وابستگی خارجی، اجرای دائمی یا فعال‌سازی خودکار. فقط در صورت نیاز و پس از آزمون محیط مقصد استفاده شوند؛ راهنما بخشی از context اجباری نیست. [شواهد آزمون و محدودیت‌ها](03-software-development/VALIDATION.md).

## Efficiency Preview v0.2 — افزونهٔ اختیاری کاهش مصرف منابع

[راهنمای پنج ابزار محلی](03-software-development/templates/PORI_EFFICIENCY_PREVIEW.fa.md) — Token Intelligence، Smart Gate Planner، Capsule v0.2، Context Budget Inspector و Index v0.2. نسخهٔ پایه و ابزارهای v0.1 محفوظ‌اند؛ نصب فایل‌ها به معنی فعال‌سازی نیست. بدون مدل/API اضافی، ارسال مستقل داده، وابستگی خارجی، Hook یا بارگذاری اجباری. [شواهد آزمون و محدودیت‌ها](03-software-development/VALIDATION_EFFICIENCY_PREVIEW.md). Windows و کاهش واقعی توکن هنوز اعتبارسنجی نشده‌اند.

## Contact & support | ارتباط با پدیدآورنده

**Mehdi Porbaba — Pori AI Standard**

- Official website / وب‌سایت رسمی: [baranai.ir](https://baranai.ir)
- Telegram / تلگرام: [@porbaba](https://t.me/porbaba)
- Source and issue tracker: [Pori-ai-Standard](https://github.com/mehdiporbaba/Pori-ai-Standard)

When reporting a problem, include only a sanitized description, relevant version, and reproducible synthetic example. Do not send credentials, private source, personal data or raw production logs. These are optional contact channels; the tools do not contact them automatically.

## License & attribution | مجوز و حق انتساب

The original development standard, skills, tools, templates and accompanying documentation in this licensed snapshot are available under the [Apache License, Version 2.0](LICENSE). See [NOTICE](NOTICE) for the applicable copyright, attribution, and scope.

You may fork, use, modify, and redistribute the covered material, including for commercial purposes, under the terms of the license. Preserve the required notices, provide the license, and mark modified files as required by section 4. The upstream project and creator are **Pori AI Standard — Mehdi Porbaba (@mehdiporbaba)**. A different repository name is permitted; do not imply endorsement or use trademarks beyond the license's terms.

استفاده، Fork، تغییر و بازتوزیع بخش‌های مشمول مجوز، حتی برای کاربرد تجاری، مطابق Apache 2.0 مجاز است. هنگام بازتوزیع، اعلامیه‌های لازم حق مؤلف و انتساب، متن مجوز و اعلام تغییرات را طبق بند ۴ حفظ کنید. نام و نشانی پروژه اصلی در NOTICE ثبت شده است.

این مجوز به آثار خارج از دامنه اعلام‌شده، دارایی‌های ثالث، علائم تجاری و مواد دارای حقوق مستقل تسری ندارد. مجوز فقط برای محتوای توسعهٔ اصیل این snapshot و مستندات همراه آن است. در صورت انتقال الگوها یا ابزارها به پروژه دیگر، NOTICE و LICENSE مربوط به فایل‌های اقتباس‌شده را حفظ کنید؛ مجوز کد مستقل پروژه مقصد تغییر نمی‌کند.

## وضعیت مخزن

این مخزن شامل استاندارد مستقل توسعه نرم‌افزار، پنج اسکیل، الگوها، ابزارهای اجرایی و نمونه‌های عمومی و غیرعملیاتی است. اسکیل‌ها فقط در موقع نیاز فعال شوند. پیش از استفاده در پروژه مقصد، فرمان‌ها، نام‌فضای ابزارها، مجوزها و آزمون‌های مرتبط را بازبینی کنید. هیچ تغییر خودکار روی حافظه و فایل‌های موقت نسخه‌های قبلی انجام نشود.

نسخه استاندارد: 1.1.0-rc.1. اسکیل حافظه تطبیقی v1.0 مکمل اختیاری است.
