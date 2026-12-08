# CI policy — template

<div dir="rtl" lang="fa" align="right">

نسخه استاندارد: 1.1.0-rc.1. ابتدا وضعیت واقعی را احراز کن؛ unknown مجوز skip نیست.

| workflow/job | event/branch | paths/dependencies | gate | required? | timeout | manual acceptance | cancel-safe? |
|---|---|---|---|---|---|---|---|
| [واقعی] | [واقعی] | [transitive] | FAST/MODULE/INTEGRATION/PACKAGE/FINAL | unknown | [ ] | [ ] | no تا احراز |


- پیش‌بررسی ابزار/runner/service و هویت artifact، مجوزهای حداقلی، ورودی مصنوعی و محیط جدا.
- فقط push اتوماتیک منسوخ همان workflow/ref توسعه/بازبینی قابل لغو؛ دستی/انتشار/مهاجرت/پذیرش مستقل.
- مسیر و required status check بررسی شود؛ fail/skip/cancel/blocked پاس نیست.
- Retry حداکثر یک job برای transient اثبات‌شده و ایمن پس از بازبینی. خطای قطعی/unknown/security را بدون رفع علت تکرار نکن.
- شواهد شکست و current HEAD در CI_FAILURE_REPORT، آمار در ci-metrics.csv. no auto-merge/deploy.

</div>
