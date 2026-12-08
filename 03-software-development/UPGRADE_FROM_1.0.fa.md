<div dir="rtl" lang="fa" align="right">

# ارتقای 1.0.0 به 1.1.0-rc.1

این نسخه پیشنهادی فقط چرخه <span dir="ltr">CI/CD</span> را افزوده و اجرای واقعی <span dir="ltr">Windows/SQL</span> و اصلاحات دیگر ابزار cleanup هنوز نیازمند بررسی‌اند. ۴۸ بند سابق حفظ شده‌اند.
1. روی شاخه بازبینی، diff با نسخه پذیرفته‌شده را ببین؛ ابزار bootstrap فقط فایل جدید را کپی می‌کند، فایل موجود را بازنویسی نمی‌کند.
2. <span dir="ltr">CI_CD_STANDARD</span> و <span dir="ltr">CI_POLICY</span> و <span dir="ltr">CI_FAILURE_REPORT</span> و <span dir="ltr">ci_triage</span> و تست و اسکیل <span dir="ltr">pori-ci-triage</span> را منتقل کن؛ تغییرات AGENTS، <span dir="ltr">TEST_GATES</span>، <span dir="ltr">CURRENT_STATE</span> و شماره نسخه را دستی merge کن.
3. CI فعلی و <span dir="ltr">required checks</span> و وابستگی‌ها را تطبیق بده. نمونه workflow غیرفعال است؛ هیچ job تولید/پذیرش یا migration را به‌صورت خودکار لغو نکن.
4. ۸ آزمون جدید و تمام تست‌های موجود را در محیط مقصد اجرا کن؛ نمونه CI و <span dir="ltr">hook/config</span> را بدون مجوز فعال نکن. نسخه نهایی فقط بعد از review.

</div>
