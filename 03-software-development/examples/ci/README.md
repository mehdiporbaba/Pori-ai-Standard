# CI template

Review workflow and activate only with approval. The included sample is for the central standard's own tests. In an adopting project, adapt paths and use real gate commands, no production data, no deploy. Pin actions to verified official commits; update and audit pins. Use path filters only if appropriate: do not make a required check permanently pending due to skipped workflow. Cancel only obsolete safe development runs, not releases/migrations or evidence-critical jobs. Use least privilege, no secret exposure, no pull_request_target execution of untrusted code. Preserve failure evidence securely.

<div dir="rtl" lang="fa" align="right">

<span dir="ltr">development-checks.yml.example</span> نمونه جایگزین برای push توسعه و آزمون دستی Windows است؛ هر دو نمونه را هم‌زمان برای یک مجموعه تست فعال نکن. <span dir="ltr">CI_POLICY</span> را پیش از پذیرش تکمیل کن؛ <span dir="ltr">skipped job</span> ویندوز پذیرش ویندوز نیست. <span dir="ltr">ci-receipt.json.example</span> ساختگی است؛ لاگ خام، secret و شناسه حساس در Git ثبت نشوند.

</div>
