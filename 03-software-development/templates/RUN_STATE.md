<div dir="rtl" lang="fa" align="right">

# Run state — الگو

نسخه زنده را در .pori-local/RUN_STATE.md نگه دار؛ این الگو را در Git با داده واقعی پر نکن.
- RUN_ID / شروع / TASK: [ ]
- HEAD / branch / diff fingerprint: [ ]
- DONE: [اقدام انجام‌شده با شاهد]
- NEXT: [اولین گام تکمیل‌نشده]
- TEST: [گیت، command، exit، scope، skip]
- LOG: [مسیر رسید/لاگ خصوصی]
- SCRATCH: [root، run-id، مالکیت، وضعیت process، cleanup]
- BLOCKERS / تصمیم لازم: [ ]
پس از compaction/resume، diff و رسید را تطبیق بده و تست تکمیل‌شده با همان مبنا را بی‌دلیل تکرار نکن.

</div>
