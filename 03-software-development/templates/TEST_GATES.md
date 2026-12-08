# Test gates

<div dir="rtl" lang="fa" align="right">

| Gate | فرمان واقعی/محدوده | تریگر و معیار |
|---|---|---|
| FAST | [lint/type/syntax] | هر تغییر کوچک؛ کافی برای رفتار نیست |
| MODULE | [tests affected + dependencies] | هر تغییر رفتاری؛ تست منفی |
| INTEGRATION | [complete relevant suite] | پایان موج/قرارداد مشترک/ریسک |
| PACKAGE | [build + install/readback] | اثر بسته، نقطه عطف؛ هش/امنیت/نصب واقعی |
| FINAL | [regression + independent validation] | پذیرش محیط مقصد، sign-off مالک/متخصص |

از .pori-standard/gates.json.example نمونه بگیر و config واقعی را فقط پس از بررسی همه فرمان‌ها reviewed=true کن. Exit صفر wrapper فقط نتیجه اجرای گیت است، نه پذیرش محصول. build معتبر در همان invocation، بدون cache نتیجه تست. ثبت skip، نسخه ابزار، تغییرات مؤثر، اثر انگشت ورودی و مسیر شواهد اجباری.

</div>
