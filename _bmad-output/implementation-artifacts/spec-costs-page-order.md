---
title: 'بازچینش صفحهٔ هزینه‌ها: تبدیل‌گر اول، توضیحات آخر'
type: 'feature'
created: '2026-11-29'
status: 'done'
route: 'dispatch'
review_loop_iteration: 0
baseline_commit: '262e0d5b9276a5df41a729667ce19636bb442757'
context: []
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** صفحهٔ `/costs` کاربرپسند نیست: بالای صفحه دیوار متن راهنما و گزینه‌های هزینه می‌آید، جدول نرخ بعد از آن است و فرمی که ساتوشی و تومان را تبدیل می‌کند پایین‌تر از همه قرار دارد؛ پیش‌فرض آن هم روی ساتوشی است، در حالی که خریدار با تومان فکر می‌کند.

**Approach:** ترتیب صفحه به این شکل عوض شود: (۱) فرم تبدیل ساتوشی/تومان با پیش‌فرض تومان، (۲) گزینه‌های هزینه و نرخ مرجع و جدول برآورد، (۳) اطلاعات پرداخت (شمارهٔ شبا و کارت)، (۴) متن‌های توضیحی و منابع در پایین صفحه. دو پاراگراف بلند راهنما (`#quote-options-help` و `#quote-help`) از بالای صفحه به بخش توضیحات پایین منتقل می‌شوند؛ شناسه‌ها و ارجاع‌های `aria-describedby` حفظ می‌شوند تا متن همچنان به کنترل‌هایش وصل بماند. مقدمهٔ کوتاه بالای صفحه سر جایش می‌ماند.

## Boundaries & Constraints

**Always:** همهٔ `id`های موجود در `costs.html` حفظ شوند (هارنس جاوااسکریپت تست به فهرست آن‌ها وابسته است). `aria-describedby`ها به همان شناسه‌ها اشاره کنند. متن فارسی موجود بازنویسی نشود، فقط جابه‌جا شود. `id="quote-form"` پیش از `id="payment-details"` بماند. جدول همان سه ستون `scope="col"` و `caption` را داشته باشد.

**Never:** دست‌زدن به `pricing.py`، `market.py`، محاسبات، نرخ‌ها، هزینه‌ها، متن هشدار حقوقی، یا API. افزودن `meta keywords` یا اسکریپت درون‌خطی. تغییر فایل‌های ردیابی‌نشدهٔ `docs/` (سه فایل untracked). هیچ عملیات ریموت یا push در مرحلهٔ پیاده‌سازی.

</frozen-after-approval>

## Code Map

- `bitcoin4funsite/templates/costs.html` — تنها قالب صفحه؛ ترتیب بلوک‌ها، جای پاراگراف‌های راهنما، و `select#quote-mode`.
- `bitcoin4funsite/static/calculator.js:167` — `mode` را از DOM می‌خواند و در `submit` (خط ۲۴۲) مقدار را اعتبارسنجی می‌کند؛ هیچ تغییری لازم نیست، فقط گزینهٔ اول/`selected` قالب باید `budget_toman` باشد.
- `bitcoin4funsite/tests/test_calculator_ui.py:64` — `assertLess('id="quote-form"', 'id="payment-details"')` باید سبز بماند.
- `bitcoin4funsite/tests/test_calculator_ui.py:1058` — سه `th` با `scope="col"` و وجود `caption` در `costs.html`.
- `bitcoin4funsite/PRICING.md` §«محاسبه‌گر مبلغ دلخواه» — توضیح ترتیب صفحه و پیش‌فرض تومان اینجا ثبت می‌شود.
- `docs/*.fa.md` — هر سندی که ترتیب بخش‌های صفحهٔ هزینه‌ها را توصیف می‌کند با grep پیدا و به‌روز شود.

## Tasks & Acceptance

**Execution:**
- [ ] `bitcoin4funsite/templates/costs.html` — `section.quote-calculator` پیش از بلوک `h2#market-title`/گزینه‌ها/`#market-data` منتقل شود؛ `<option value="budget_toman" selected>` اول بیاید؛ `#quote-options-help` و `#quote-help` از بالای صفحه حذف و در بخش `cost-explanation` پایین با همان `id`ها درج شوند — چون مالک خواسته متن‌ها به پایین بروند و ترتیب فرم/جدول/پرداخت/توضیحات عوض شود.
- [ ] `bitcoin4funsite/tests/test_calculator_ui.py` — تست ترتیب و پیش‌فرض اضافه شود — تا این ترتیب در تغییرهای بعدی نشکند.
- [ ] `bitcoin4funsite/PRICING.md` — یک بند کوتاه دربارهٔ ترتیب صفحه و پیش‌فرض تومان — مستندات باید با رفتار یکی باشد.
- [ ] `docs/` (فقط فایل‌های tracked) — هر جا ترتیب صفحه توصیف شده، به‌روز شود — مستندات باید با رفتار یکی باشد.

**Acceptance Criteria:**
- Given پاسخ `GET /costs`، when HTML رندر می‌شود، then `index('id="quote-form"') < index('id="quote-table"') < index('id="payment-details"') < index('id="formula-title"')`.
- Given صفحه بدون هیچ انتخابی بار شده، when `select#quote-mode` خوانده می‌شود، then مقدار پیش‌فرض `budget_toman` است و گزینهٔ «بودجهٔ کل؛ تومان» `selected` دارد.
- Given دو پاراگراف راهنما، when DOM خوانده می‌شود، then `id="quote-options-help"` و `id="quote-help"` هر دو بعد از `id="payment-details"` هستند و هر `aria-describedby` موجود در صفحه به یک `id` موجود اشاره می‌کند.
- Given مجموعهٔ تست سایت، when `python -m pytest tests -q` اجرا می‌شود، then همه سبز است.

## Implementation Notes
- بازبینی سه‌لایه اجرا شد (blind-hunter، edge-case-hunter، verification-gap). اصلاح‌ها با دست کوچک اعمال شد، نه با بازسازی کد.
- `section.quote-calculator` به sibling بالای `#market-panel` منتقل شد (نه فرزند اول آن) تا `h2#market-title` پیش از محتوای خودش بیاید؛ کلاس `shell` برای عرض لازم بود.
- دو پاراگراف راهنما در پایان صفحه، در بخش مستقل «راهنمای گزینه‌های هزینه و فرم تبدیل» با `h2#controls-help-title` نشستند تا ارجاع‌شان به کنترل‌های بالای صفحه گم نشود.
- یک `<noscript>` اختصاصی کنار فرم تبدیل اضافه شد، چون پیام بدون‌جاوااسکریپت قبلی پایین صفحه مانده بود.
- `calculator.js`: شنوندهٔ `input` روی `#quote-quantity` اضافه شد تا نتیجهٔ کهنه پس از تغییر تعداد کارت پاک شود (گزینه‌ها حالا زیر نتیجه‌اند و این مسیر عادی شده است).
- تست‌ها سخت‌تر شدند: `id="market-panel"` (دروازهٔ اجرای `calculator.js`)، محتوای واقعی دو پاراگراف منتقل‌شده، و تطبیق کنترل‌به‌کنترل `aria-describedby`.
- `PRICING.md`: تناقض ترتیب حالت‌ها (ساتوشی‌اول در برابر تومان‌اول) رفع شد و دو شناسهٔ لاتین روی خط مستقل آمدند.


- تصمیم‌های مالک در دسترس نبود؛ کم‌ریسک‌ترین خوانش انتخاب شد: فقط دو پاراگراف بلند راهنما جابه‌جا می‌شوند، مقدمهٔ کوتاه `page-deck` بالای صفحه می‌ماند، و متن‌ها بازنویسی نمی‌شوند.
- سه فایل untracked در `docs/` دست‌نخورده و خارج از کامیت می‌مانند.

## Review Triage Log

| # | finding | verdict | evidence / route |
|---|---------|---------|------------------|
| B1 | پاراگراف‌های منتقل‌شده ارجاع‌شان را از دست داده‌اند | medium | تأیید شد: «دو راه دارید» بدون مقدمه در انتهای صفحه بود. patch — بخش مستقل با `h2#controls-help-title` |
| B2 | پاراگراف‌ها زیر heading اشتباه (روش محاسبه) هستند | medium | تأیید شد؛ همان اصلاح B1 آن‌ها را از `formula-title` بیرون آورد. patch |
| B3 | قواعد ورودی از کنار input دور شده‌اند | medium | واقعی است، اما دقیقاً همان چیزی است که مالک خواست (متن به پایین). پیام `reject()` سر جایش است. defer |
| B4 | واحد انتخاب‌شده کنار input دیده نمی‌شود | medium | واقعی؛ افزودن متن تازه در تضاد با «جابه‌جایی بدون بازنویسی» است. defer |
| B5 | «همان نرخ و هزینه‌های جدول» به جلو اشاره می‌کند | low | متن موجود بازنویسی نشد و جدول در همان صفحه است؛ آسیب روزمره ندارد. reject |
| B6 | نتیجه نمی‌گوید با کدام گزینه‌ها ساخته شده | low | واقعی ولی پیش از این تغییر هم نبود؛ افزودنش سطح تازه است. defer |
| B7 | تغییر تعداد کارت نتیجهٔ کهنه را پاک نمی‌کند | medium | تأیید شد در کد: `speed`/`posted`/`hasWallet` به `selectQuote()` وصل‌اند و `quantityInput` هیچ شنونده‌ای نداشت. patch |
| B8 | پیام بدون‌جاوااسکریپت از کنار فرم دور افتاد | medium | تأیید شد. patch — `<noscript>` اختصاصی کنار فرم |
| B9 | پیوند دیداری میان کنترل و توضیحش نیست | low | واقعی؛ `aria-describedby` کار می‌کند و بازطراحی رابط خارج از این تغییر است. defer |
| B10 | `#quote-options-help` از داخل fieldset بیرون افتاد | low | شناسه‌ها resolve می‌شوند و مالک جابه‌جایی را خواست. reject |
| B11 | چیزی نمی‌گوید تغییر گزینه نتیجه را باطل می‌کند | low | نادرست: `invalidate()` وضعیت را به «برای مقدار و واحد انتخاب‌شده، محاسبه را بزنید» برمی‌گرداند. false |
| B12 | توصیف ترتیب در PRICING ناقص است | low | سطح جزئیات سند فرمول نیست؛ ترتیب کلی ثبت شد. defer |
| B13 | PRICING با پاراگراف قبلی تناقض دارد | medium | تأیید شد: پاراگراف قبل ساتوشی‌اول بود. patch |
| B14 | PRICING قراردادی قوی‌تر از تست ادعا می‌کند | medium | تأیید شد؛ تست به تطبیق کنترل‌به‌کنترل سخت‌تر شد. patch |
| B15 | جملهٔ PRICING سه ادعا را در یک جمله فشرده کرده | low | patch — جمله بازنویسی و سلکتور CSS حذف شد |
| B16 | ریسک bidi در جملهٔ تازهٔ PRICING | medium | patch — دو شناسه روی خط مستقل |
| B17 | خروجی شکست تست تشخیصی نیست | low | patch — `missing` و دیکشنری موقعیت‌ها گزارش می‌شوند |
| B18 | ادعای aria در تست تقریباً تهی است | medium | تأیید شد؛ patch — پنج کنترل با توضیح متناظرشان سنجیده می‌شوند |
| B19 | متن منتقل‌شده هیچ نگهبانی ندارد | medium | patch — چهار عبارت شاخص داخل بخش منتقل‌شده assert شد |
| B20 | `id="quote-table"` فقط برای تست است | low | لنگر مشروع برای لینک و تست است؛ نگه داشتنش هزینه ندارد. reject |
| B21 | تست جدید با تست موجود هم‌پوشانی دارد | low | دو ادعا بازه‌های متفاوتی را می‌سنجند؛ ادغام ریسک بی‌فایده است. reject |
| B22 | نام تست همهٔ ادعاها را توصیف نمی‌کند | low | cosmetic؛ بازنام‌گذاری سودی ندارد. reject |
| B23 | برای جابه‌جایی، تغییر CSS همراه نشده | medium | فاصلهٔ `margin-top:32px` زیر هدر بزرگ‌تر می‌شود؛ پس از استقرار در مرورگر واقعی بررسی می‌شود. patch-در-انتظار-بررسی |
| B24 | شکل live-region برای `#quote-result` بازبینی نشده | low | پیش از این تغییر هم همین بود. defer |
| B25 | متن noscript دو بلوک را یکی می‌گیرد | low | patch — noscript تازه مخصوص فرم است و متن قبلی دست‌نخورده ماند |
| E1 | پیش‌فرض تومان شد ولی `#quote-help` می‌گوید انتخابش کنید | medium | واقعی، اما بازنویسی متن ممنوع بود. defer |
| E2 | بازدیدکنندهٔ بدون JS به دکمهٔ غیرفعال می‌رسد | low | همان B8؛ patch |
| V1 | `#quote-options-help` فقط با id سنجیده می‌شود | medium | patch — assert محتوای شاخص (B19) |
| V2 | `id="market-panel"` هیچ تستی ندارد | medium | patch — `assertIn` اضافه شد |
| V3 | هارنس JS هنوز پیش‌فرض قدیمی را می‌نشاند | low | هارنس در هر سناریو mode را صریح می‌گذارد و منطق JS مقدار اولیه را نمی‌خواند. false |

## Verification Log

- `.venv/bin/python -m pytest bitcoin4funsite/tests -q` → 421 passed, 5 skipped (دو بار: پس از پیاده‌سازی و پس از اصلاح‌های بازبینی).
- `python scripts/build_github_pages.py` → exit 0.

## Verification

**Commands:**
- `cd bitcoin4funsite && python -m pytest tests -q` — expected: همهٔ تست‌ها pass.
- `python scripts/build_github_pages.py /tmp/pd-costs-order` — expected: ساخت آینه بدون خطا.

**Manual checks (if no CLI):**
- بارگذاری `/costs` در مرورگر واقعی: اول فرم تبدیل با پیش‌فرض تومان، بعد گزینه‌ها و نرخ و جدول، بعد شبا/کارت، بعد توضیحات؛ در عرض موبایل چیزی بریده نشود.
