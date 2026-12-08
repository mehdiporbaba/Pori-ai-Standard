<div dir="rtl" lang="fa" align="right">

# pori-adaptive-memory — v1.0 (پیشنهاد تکمیلی Pori AI Standard)


هدف: یادگیری گزینشی، تبدیل خطا به کنترل اجرایی، و رشد حافظه از راه Distillation نه انباشت. این اسکیل یک journal روزانه، حافظه خودکار سراسری یا موتور هوش مصنوعی جداگانه نیست. چهار اسکیل پیشین و ۶۰ بند استاندارد پابرجا هستند.

## نصب و استفاده


پوشه کامل <span dir="ltr">`pori-adaptive-memory/`</span> را در <span dir="ltr">`.agents/skills/`</span> پروژه قرار دهید؛ فایل‌های موجود را بازنویسی نکنید. اگر از bootstrap استاندارد مرکزی استفاده می‌کنید، این پوشه نیز با همان <span dir="ltr">copy-missing-only</span> منتقل می‌شود. در <span dir="ltr">AGENTS.md</span> موجود فقط قاعده کوتاه زیر را پس از بازبینی ادغام کنید؛ تمام این README یا منابع را در AGENTS کپی نکنید:

> برای خطای تکرارشونده یا تجربهٔ تأییدشدهٔ پرهزینه فقط اسکیل <span dir="ltr">pori-adaptive-memory</span> را در مسیر مربوط فعال کن؛ حافظهٔ کل را نخوان. کنترل قطعی را بر ثبت متن ترجیح بده. Distillation فقط در عبور از بودجه، تعارض یا بازبینی ضروری؛ قواعد ایمنی مستقل‌اند.

ابتدا <span dir="ltr">`references/store.md`</span> را برای راه‌اندازی بخوانید؛ شاخه بازبینی و ذخیره خصوصی داشته باشید. فایل‌های <span dir="ltr">`assets/`</span> ساختگی‌اند و به‌جز index خالی نباید بدون بررسی به حافظه زنده وارد شوند. زبان اسکیل انگلیسی کوتاه است تا دستورها و routing دقیق باشند. حافظه پروژه می‌تواند فارسی باشد؛ سقف <span dir="ltr">UTF-8</span> برای هر زبان یکسان است. اجرای ابزار به <span dir="ltr">Python 3.11+</span> و دسترسی خواندن محلی نیاز دارد؛ بدون وابستگی خارجی، شبکه یا مدل اضافی. برای تست ابزار، از ریشه پروژه یک خط:

</div>

```powershell
python -B -m unittest discover -s .agents/skills/pori-adaptive-memory/tests -v
```


<div dir="rtl" lang="fa" align="right">

## دروازه‌ها


- تکرار عادی کار، تایپوی یک‌باره، Task موفق، خلاصه نشست: ثبت صفر. <span dir="ltr">RUN_STATE</span> و <span dir="ltr">CURRENT_STATE</span> همچنان فقط برای کاربرد اصلی خود هستند.
- مشکل قابل تکرار با علت احرازشده، حداقل دو رخداد یا اثر مهم و احتمال استفاده مجدد، و نبود کنترل قابل کشف: ثبت یک پیشنهاد، ترجیح تست/guard؛ اگر fingerprint وجود دارد فقط بازبینی همان.
- بودجه حافظه: ۳۲ رکورد فعال، آستانه ۲۴، ۱۶ <span dir="ltr">KiB index</span>، ۱۲۰۰ بایت یادداشت و ۳ KiB خروجی هر recall. ۲ تا ۴ رکورد هم‌خانواده در یک Distillation. مرحلهٔ discover حداکثر ۵ selector و ۱ KiB، بدون خواندن یادداشت؛ هیچ خواندن اجباری در تمام Taskها؛ <span dir="ltr">hard limit</span> مجوز حذف الزامات حساس نیست.
- Distillation واقعی: شمار و اندازه canonical فعال باید کاهش یابد، routeها و fingerprintهای سابق (alias) حفظ شوند و تاریخچه از طریق <span dir="ltr">Git ref</span> و IDs قابل بازیابی باشد. بررسی معنایی و آزمون‌های رگرسیون جداگانه لازم‌اند. فایل قدیمی به دلیل سن یا صرفاً عبور از حد حذف نمی‌شود.

## منابع طراحی


- <span dir="ltr">[OpenAI — Rethinking skills and prompts](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)</span>: اسکیل کوچک، راهنمایی متناسب با Task و جلوگیری از بارگذاری اضافی.
- <span dir="ltr">[OpenAI — Using skills to accelerate OSS maintenance](https://developers.openai.com/blog/skills-agents-sdk)</span>: metadata، <span dir="ltr">progressive disclosure</span> و workflowهای قابل استفاده مجدد.
- <span dir="ltr">[OpenAI — Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills)</span>: ارزیابی trigger و رفتار واقعی اسکیل؛ آزمون ابزار معادل آزمون رفتار مدل نیست.

اعداد بودجه در این نسخه انتخاب مهندسی پیشنهادی‌اند، نه محدودیت رسمی Codex یا صرفه‌جویی اندازه‌گیری‌شده. آزمون Python فقط کنترل‌های قطعی مسیریاب را اعتبارسنجی می‌کند؛ نحوه فعال‌سازی واقعی Codex و مصرف توکن باید روی taskهای مقایسه‌پذیر و نسخه نصب‌شده سنجیده شود.

برای ارزیابی اختیاری رفتار واقعی Codex در پایلوت یا نقطهٔ عطف، فقط در زمان ارزیابی فایل <span dir="ltr">`references/eval.md`</span> را بخوانید؛ اجرای آن در پایان هر Task لازم نیست. هیچ تغییر اجباری در قواعد قبلی استاندارد یا پیکربندی سراسری انجام نمی‌شود.

</div>
