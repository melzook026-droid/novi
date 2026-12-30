---
name: "NOVIX — نوفيكس"
description: "نظام التصميم الرسمي لتطبيق نوفيكس (NOVIX) الاجتماعي الترفيهي — هوية ليلية فاخرة بالأرجواني الملكي والنيون والذهب الفاخر مع تخطيط عربي RTL متكامل."
---

## Overview

**نوفيكس (NOVIX)** — *"عالمك الاجتماعي في مكان واحد"* — منصة اجتماعية ترفيهية متكاملة مصممة لأجهزة أندرويد باللغة العربية أولاً (`dir="rtl"`) مع دعم اختياري للغة الإنجليزية. تجمع التجربة بين الغرف الصوتية التفاعلية، الألعاب الجماعية، المجتمعات، البث والقصص، الهدايا الافتراضية، والمحفظة الرقمية ضمن هوية بصرية **مستقبلية فاخرة (Futuristic Luxury Social)**.

تعتمد الواجهة على **الوضع الداكن الافتراضي (Dark Mode)** بخلفيات ليلية عميقة مريحة للعين (`#14121B` و `#0F0D16`)، تتوهج فوقها لمسات **الأرجواني الملكي** و**النيون الأرجواني**، بينما يُخصَّص **الذهب الفاخر** لشارات VIP، الهدايا النادرة، المكافآت، ونقاط التميّز.

---

## Colors

تستمد لوحة الألوان هويتها من أربعة أعمدة رئيسية: **الأرجواني الملكي** للثقة والهوية الأساسية، **النيون الأرجواني** للتفاعل والحيوية، **الذهب الفاخر** للفخامة والمكافآت وعضويات VIP، و**الأسود العميق** كقاعدة ليلية تبرز التباين والعمق.

- **Brand Accents:** ألوان الهوية الثابتة للشارات، التدرجات الفاخرة، وحالات النجاح والتنبيه.
- **Dark Mode Primary:** الأرجواني الفاتح المتوهج (`#D3BBFF`) على خلفيات ليلية عميقة، مع حاويات أرجوانية ملكية (`#6D28D9`).
- **Luxury Gold (`tertiary`):** مخصص لتمييز مستويات VIP، العملات، التصنيفات الذهبية، وأزرار الترقية.

```yaml
colors:
  royal-purple: "#6D28D9"
  neon-purple: "#A855F7"
  luxury-gold: "#D4AF37"
  deep-black: "#0D0B14"
  success: "#22C55E"
  on-success: "#052E16"
  warning: "#F59E0B"
  on-warning: "#271500"
  info: "#38BDF8"
  on-info: "#082F49"
  light:
    primary: "#5300B7"
    on-primary: "#FFFFFF"
    primary-container: "#6D28D9"
    on-primary-container: "#DAC5FF"
    secondary: "#8127CF"
    on-secondary: "#FFFFFF"
    secondary-container: "#9C48EA"
    on-secondary-container: "#FFFBFF"
    tertiary: "#735C00"
    on-tertiary: "#FFFFFF"
    tertiary-container: "#CCA830"
    on-tertiary-container: "#4F3E00"
    error: "#BA1A1A"
    on-error: "#FFFFFF"
    error-container: "#FFDAD6"
    on-error-container: "#93000A"
    background: "#FDF7FF"
    on-background: "#1C1A24"
    surface: "#FDF7FF"
    surface-dim: "#DED8E5"
    surface-bright: "#FDF7FF"
    surface-container-lowest: "#FFFFFF"
    surface-container-low: "#F8F1FF"
    surface-container: "#F2EBF9"
    surface-container-high: "#ECE6F3"
    surface-container-highest: "#E6E0EE"
    on-surface: "#1C1A24"
    surface-variant: "#E9DFF4"
    on-surface-variant: "#4A4455"
    outline: "#7B7486"
    outline-variant: "#CCC3D7"
    inverse-surface: "#322F39"
    inverse-on-surface: "#F5EEFC"
    inverse-primary: "#D3BBFF"
  dark:
    primary: "#D3BBFF"
    on-primary: "#3F008D"
    primary-container: "#6D28D9"
    on-primary-container: "#DAC5FF"
    secondary: "#DDB7FF"
    on-secondary: "#490080"
    secondary-container: "#6F00BE"
    on-secondary-container: "#D6A9FF"
    tertiary: "#E9C349"
    on-tertiary: "#3C2F00"
    tertiary-container: "#CCA830"
    on-tertiary-container: "#4F3E00"
    error: "#FFB4AB"
    on-error: "#690005"
    error-container: "#93000A"
    on-error-container: "#FFDAD6"
    background: "#14121B"
    on-background: "#E6E0EE"
    surface: "#14121B"
    surface-dim: "#14121B"
    surface-bright: "#3B3842"
    surface-container-lowest: "#0F0D16"
    surface-container-low: "#1C1A24"
    surface-container: "#211E28"
    surface-container-high: "#2B2933"
    surface-container-highest: "#36333E"
    on-surface: "#E6E0EE"
    surface-variant: "#4A4455"
    on-surface-variant: "#CCC3D7"
    outline: "#958DA1"
    outline-variant: "#4A4455"
    inverse-surface: "#E6E0EE"
    inverse-on-surface: "#322F39"
    inverse-primary: "#7331DF"
```

---

## Typography

يعتمد النظام على خط **Cairo** للعناوين والشعارات لما يمنحه من طابع هندسي عربي عصري وحاد، وخط **IBM Plex Sans Arabic** للنصوص الوظيفية والقوائم لضمان أعلى درجات الوضوح على شاشات الهواتف، وخط **Spline Sans Mono** للأرقام التسلسلية والرموز البرمجية وأرصدة العملات.

```yaml
typography:
  display-lg:
    fontFamily: "Cairo"
    fontSize: 40px
    fontWeight: 800
    lineHeight: 48px
    letterSpacing: 0px
  display-lg-mobile:
    fontFamily: "Cairo"
    fontSize: 28px
    fontWeight: 800
    lineHeight: 36px
    letterSpacing: 0px
  headline-lg:
    fontFamily: "Cairo"
    fontSize: 34px
    fontWeight: 700
    lineHeight: 42px
    letterSpacing: 0px
  headline-lg-mobile:
    fontFamily: "Cairo"
    fontSize: 22px
    fontWeight: 700
    lineHeight: 30px
    letterSpacing: 0px
  headline-md:
    fontFamily: "Cairo"
    fontSize: 20px
    fontWeight: 700
    lineHeight: 28px
    letterSpacing: 0px
  headline-sm:
    fontFamily: "Cairo"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 24px
    letterSpacing: 0px
  title-lg:
    fontFamily: "Cairo"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 22px
    letterSpacing: 0px
  title-md:
    fontFamily: "IBM Plex Sans Arabic"
    fontSize: 15px
    fontWeight: 600
    lineHeight: 22px
    letterSpacing: 0px
  title-sm:
    fontFamily: "IBM Plex Sans Arabic"
    fontSize: 13px
    fontWeight: 600
    lineHeight: 18px
    letterSpacing: 0px
  body-lg:
    fontFamily: "IBM Plex Sans Arabic"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0px
  body-md:
    fontFamily: "IBM Plex Sans Arabic"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0px
  body-sm:
    fontFamily: "IBM Plex Sans Arabic"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 18px
    letterSpacing: 0px
  label-lg:
    fontFamily: "IBM Plex Sans Arabic"
    fontSize: 13px
    fontWeight: 600
    lineHeight: 18px
    letterSpacing: 0px
  label-md:
    fontFamily: "IBM Plex Sans Arabic"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: 0px
  label-sm:
    fontFamily: "IBM Plex Sans Arabic"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 14px
    letterSpacing: 0px
  mono-md:
    fontFamily: "Spline Sans Mono"
    fontSize: 13px
    fontWeight: 600
    lineHeight: 18px
    letterSpacing: 0px
```

---

## Layout & Spacing

تُبنى جميع الشاشات على شبكة مرنة مصممة لهواتف أندرويد بعرض أساسي `390px` مع دعم كامل للاتجاه من اليمين إلى اليسار (`dir="rtl"`). يعتمد الإيقاع على مضاعفات `4px` و `8px` مع هوامش جانبية ثابتة `16px`، وشريط تنقل سفلي ثابت خماسي التبويبات (`الرئيسية`، `المحادثات`، `الألعاب`، `المجتمع`، `حسابي`).

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 12px
  gutter-lg: 16px
  gutter-xl: 24px
  section: 28px
  page-margin: 16px
  nav-height: 72px
```

---

## Elevation & Depth

يستخدم التطبيق **طبقات العمق اللونية (Tonal Layering)** بدلاً من الظلال الثقيلة:
- الخلفية الأساسية `surface` (`#14121B`) تحتضن الأقسام.
- البطاقات العادية ترتفع إلى `surface-container` (`#211E28`) أو `surface-container-low` (`#1C1A24`).
- البطاقات التفاعلية والعناصر البارزة تستخدم `surface-container-high` (`#2B2933`) مع حدود شفافة دقيقة (`outline-variant` بنسبة 30%) أو توهج خفيف أرجواني/ذهبي للغرف المباشرة وعضويات VIP.

---

## Shapes

تمنح الزوايا المستديرة الواسعة مظهرًا ودودًا وعصريًا يليق بمنصة اجتماعية ترفيهية، مع تدرج واضح بين الأزرار الصغيرة والبطاقات الكبيرة.

```yaml
rounded:
  sm: 8px
  DEFAULT: 12px
  md: 16px
  lg: 20px
  xl: 28px
  full: 9999px
```

---

## Motion & Micro-interaction

الحركة في نوفيكس سريعة، سلسة، وموجهة بالبيانات: استجابة فورية عند الضغط على الأزرار أو إرسال الهدايا، مع نبضات هادئة لمؤشرات البث المباشر والميكروفونات النشطة دون إرباك بصري.

```yaml
motion:
  state-change:
    duration: 120ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 240ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
  surface-exit:
    duration: 150ms
    delay: 0ms
    timingFunction: cubic-bezier(0.3, 0, 1, 1)
```

---

## Voice & Content Strategy

- **النبرة:** ودودة، حيوية، عصرية، ومشجعة على التفاعل الاجتماعي واللعب.
- **اللغة:** العربية الفصحى المبسطة القريبة من المستخدم العربي، مع أفعال واضحة على الأزرار (*انضم الآن*، *أرسل هدية*، *ابدأ اللعب*، *ترقية إلى VIP*) وتجنب العبارات الجامدة.
- **الأرقام والعملات:** تُعرض الأرقام بصيغة موحدة (`tabular-nums`) مع رموز العملات والخبرة (`XP`) والنقاط بوضوح تام.
- **حالات الفراغ:** كل قائمة فارغة تحمل أيقونة معبّرة، جملة دافئة، وزر إجراء مباشر.

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Avatar** → `@components/avatar.html` — `avatar-image`, `avatar-editable`
- **Badge** → `@components/badge.html` — `badge-numeric`, `badge-dot`
- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Tabs** → `@components/tabs.html` — `tabs-horizontal`, `tabs-with-icon`
