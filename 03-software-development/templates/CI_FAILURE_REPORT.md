# CI failure report — template

<div dir="rtl" lang="fa" align="right">

- تاریخ، workflow/job، run ID/attempt، event/ref، HEAD اجرای واقعی و HEAD فعلی، URL خصوصی مجاز:
- اولین step ناموفق، exit code یا وضعیت، شاهد کوتاه پاک‌سازی‌شده، نسخه runner/tool/service:
- دسته: infrastructure_transient / infrastructure_deterministic / provenance / fixture / assertion / security / unknown.
- آیا اختلال گذرا اثبات شده؟ شاهد: unknown. آیا retry هدفمند ایمن است؟ no تا بازبینی. تعداد retry قبلی:
- اثر: گیت‌ها و آزمون‌هایی که واقعاً اجرا نشدند؛ پذیرش blocked/unknown.
- علت ریشه‌ای، تغییر لازم، commit اصلاح، run جدید و پوشش تست واقعی:
- لاگ کامل خصوصی (مسیر مجاز)، cleanup، هزینه runner و توکن جدا، next:
- نتیجه ابزار ci_triage (صرفاً توصیه، نه مجوز یا نتیجه CI):

</div>
