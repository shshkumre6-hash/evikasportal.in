# E-Vikas Portal – evikasportal.in

MP E-Token / E-Vikas पोर्टल की स्वतंत्र हिंदी सूचना वेबसाइट (single page: HTML + CSS + vanilla JS)।

## GitHub Pages पर अपलोड
1. GitHub पर नया repository बनाएं (जैसे `evikasportal`).
2. इस फोल्डर की **सभी फाइलें** (`index.html`, `images/`, `robots.txt`, `sitemap.xml`, `CNAME`, `.nojekyll`, `404.html`, icons) repository के root में अपलोड करें।
3. Settings → Pages → Source: `Deploy from a branch` → Branch: `main` / `/ (root)`.
4. Custom domain में `evikasportal.in` रखें, और "Enforce HTTPS" चालू करें।
5. डोमेन DNS: A records → `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153` (और `www` के लिए CNAME → `<username>.github.io`).
6. Google Search Console में `https://evikasportal.in/` जोड़कर `sitemap.xml` सबमिट करें।

## रखरखाव
- "ताज़ा सूचनाएं" सेक्शन में सिर्फ आधिकारिक पोर्टल से देखी गई सूचना डालें और "अंतिम जांच" की तारीख बदलें।
- सूचना बदलने पर `sitemap.xml` की `lastmod` भी अपडेट करें।

## AdSense के लिए जरूरी पेज
`about.html`, `contact.html`, `privacy-policy.html`, `disclaimer.html`, `terms.html` बने हुए हैं।
**अपलोड से पहले** इन फाइलों में लाल डिब्बे वाले `[यहां अपना ईमेल लिखें]` और `[यहां अपना/संस्था का नाम लिखें]` को अपनी असली जानकारी से बदलें (खोजें: `class="todo"`)।
AdSense अप्रूव होने के बाद अपना Publisher ID लेकर root में `ads.txt` बनाएं।
