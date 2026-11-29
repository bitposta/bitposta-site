# کارهای معوق

- source_spec: `_bmad-output/implementation-artifacts/spec-costs-page-order.md`
  summary: یک راهنمای کوتاه کنار کادر مبلغ بگذار تا قواعد ورودی (ارقام انگلیسی، حداقل ۵۰۱ ساتوشی، سقف ۲۱ میلیون بیت‌کوین، حداکثر ۳۲ رقم) همان‌جا دیده شود.
  evidence: پاراگراف `#quote-help` که این قواعد را داشت به پایین صفحه منتقل شد و تنها راهنمای کنار کادر، برچسب عمومی «عدد را با واحدی که انتخاب کردید بنویسید» است؛ خطا فقط پس از submit رد‌شده دیده می‌شود.
- source_spec: `_bmad-output/implementation-artifacts/spec-costs-page-order.md`
  summary: واحد انتخاب‌شده (تومان یا ساتوشی) را کنار کادر ورودی هم نشان بده.
  evidence: با پیش‌فرض تومان، کادر ورودی هیچ نشانهٔ واحدی ندارد و کاربر می‌تواند ساتوشی را در کادر تومان بنویسد؛ افزودن این نشانه متن تازه است و در دامنهٔ «جابه‌جایی بدون بازنویسی» نبود.
- source_spec: `_bmad-output/implementation-artifacts/spec-costs-page-order.md`
  summary: در نتیجهٔ محاسبه، گزینه‌هایی که عدد از آن‌ها ساخته شده (سرعت کارمزد، پست، کیف پول) را هم بازگو کن.
  evidence: گزینه‌ها اکنون زیر نتیجه هستند و نتیجه فقط تعداد کارت را می‌گوید؛ این کمبود پیش از این تغییر هم بود.
- source_spec: `_bmad-output/implementation-artifacts/spec-costs-page-order.md`
  summary: پیوند دیداری میان هر کنترل و توضیحش برقرار کن؛ اکنون فقط `aria-describedby` وصل است و کاربر بینا هیچ اشاره‌ای به متن پایین ندارد.
  evidence: `#quote-options-help` توسط پنج عنصر ارجاع می‌شود ولی هیچ لینک یا اشارهٔ درون‌خطی به آن نیست.
- source_spec: `_bmad-output/implementation-artifacts/spec-costs-page-order.md`
  summary: توصیف کامل ترتیب صفحه در `PRICING.md` را با بخش‌های فرعی (پیام بارگیری نرخ، هشدار نرخ قدیمی، noscript، دکمهٔ رفتن به پرداخت) تکمیل کن.
  evidence: سند فعلاً فقط چهار بلوک اصلی را نام می‌برد؛ سطح جزئیات آن سند فرمول است، نه نقشهٔ DOM.
- source_spec: `_bmad-output/implementation-artifacts/spec-costs-page-order.md`
  summary: شکل live-region کارت نتیجه را بازبینی کن؛ `role="region" aria-live="polite" aria-atomic="true"` کل بلوک را با هر محاسبه اعلام می‌کند.
  evidence: بلوک نتیجه هشت ردیف، سه عنوان گروه و پنج پاراگراف دارد و اکنون اولین اعلام طولانی صفحه است.
- source_spec: `_bmad-output/implementation-artifacts/spec-costs-page-order.md`
  summary: جملهٔ آغازین `#quote-help` («دو راه دارید … انتخاب کنید») را با پیش‌فرض تازهٔ تومان هماهنگ کن.
  evidence: گزینهٔ تومان اکنون از پیش انتخاب شده و متن همچنان می‌گوید آن را انتخاب کنید؛ بازنویسی متن در این تغییر ممنوع بود.
