# Avital Babies — Website

אתר סטטי מלא, מוכן להעלאה ל-Vercel. אין צורך ב-build, אין תלויות — פשוט מעלים.

## מה יש בפנים
- `index.html` — דף בית
- `about.html` — עמוד "הסיפור שלנו"
- `journal.html` — אינדקס המאמרים עם סינון לפי קטגוריה
- `articles/` — **31 מאמרים** מלאים ב-5 קטגוריות (Fabrics & Quality, Style & Wardrobe, Nursery & Home, Everyday Care, Slow Parenting)
- `images/` — התמונות של המותג (דחוסות לווב)
- `style.css`, `404.html`, `sitemap.xml`, `robots.txt`, `vercel.json`

## העלאה ל-Vercel (הדרך הפשוטה)
1. נכנסים אל https://vercel.com ומתחברים.
2. לוחצים **Add New → Project → Deploy** ובוחרים את התיקייה, או פשוט גוררים את כל התיקייה אל https://vercel.com/new (Drag & Drop).
3. Framework Preset: **Other** (אתר סטטי). בלי Build Command, בלי Output Directory.
4. Deploy — וזה באוויר.

`vercel.json` כבר מוגדר עם `cleanUrls`, כך שהכתובות יהיו נקיות (למשל `/articles/muslin-guide` בלי `.html`).

## חשוב לפני חיבור דומיין אמיתי
כל הקנוניקלים, ה-sitemap וה-schema מצביעים כרגע על placeholder: `https://avitalbabies.com`.
כשיש לכם דומיין סופי, יש שתי אפשרויות:
- **בלי פייתון:** חיפוש-והחלפה של `https://avitalbabies.com` לדומיין האמיתי בכל הקבצים (כל עורך קוד עושה את זה על תיקייה שלמה).
- **עם פייתון:** לשנות את `SITE` בראש `build.py` ולהריץ `python3 build.py` — כל האתר נבנה מחדש.

## GEO — מה כבר מובנה באתר
- **Schema.org JSON-LD** בכל עמוד: Organization, WebSite, ובכל מאמר — Article + FAQPage + BreadcrumbList
- **FAQ בכל מאמר** (3 שאלות-תשובות) — הפורמט שמנועי AI אוהבים לצטט
- **Key Takeaways** בראש כל מאמר — תשובות ישירות וברות-שליפה
- **E-E-A-T מבוסס ניסיון:** בלוק "A note from us" בכל מאמר שמבהיר שהתוכן מבוסס ניסיון אישי וחוכמה יומיומית, לא ייעוץ רפואי — עם הפניה לרופא ילדים בנושאים רפואיים
- **קישורים פנימיים** צולבים בין המאמרים, breadcrumbs, כותרות היררכיות (H1 יחיד, H2/H3)
- **מטא:** title + description ייחודיים לכל עמוד, canonical, Open Graph, alt מפורט לכל תמונה
- **sitemap.xml + robots.txt** מוכנים לרישום ב-Google Search Console
- תאריכי פרסום גלויים ומוטמעים ב-schema

## עריכת תוכן בהמשך
המאמרים כתובים ב-`articles_1.py`, `articles_2.py`, `articles_3.py`. עורכים שם (או מוסיפים מאמר חדש לרשימה), מריצים `python3 build.py`, ומעלים מחדש. אפשר גם לערוך ישירות את קבצי ה-HTML אם לא נוגעים בפייתון.

## בהמשך: קישורי חנויות
כשיהיו חנויות שמוכרות את המוצרים — המקום הטבעי הוא כפתור בהדר, סקשן ה-"Coming soon" בדף הבית, והפוטר. אשמח לעזור להוסיף כשזה רלוונטי.
