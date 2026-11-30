# Iben Sena Language Institute

A responsive static website with landing and privacy pages in English, Arabic (RTL), and German. About, FAQ, and Contact link to sections of the landing page. Their former URLs redirect to the corresponding sections.

## Preview and upload

Run `python3 -m http.server 8000 --directory dist` from this folder, then open http://localhost:8000/ in a browser. Upload the **contents** of `dist/` to your static host. Use a host that serves directory indexes so URLs such as `/ar/privacy/` resolve to their index files.

Before deploying to a new domain, run `python3 site.py --origin https://your-domain.example` to update the canonical, language-alternate, and social-card URLs. The site itself needs no Python, build server, dependencies, or API keys.

## Make changes

- Edit the three translations and page metadata in `content.json`, then rerun the build command.
- Update the shared route templates, Google Maps addresses, and contact destinations in `site.py`. The branch cards share the area, phone numbers, and visiting-hours note. To add a branch, add an entry to `BRANCHES` and translate its name in `content.json`.
- Adjust the theme tokens at the top of `dist/assets/style.css`. Replace `dist/assets/berlin.webp` and update its alternative text and caption when swapping the hero image. The current Berlin image is illustrative and was generated with OpenAI image generation.
- The landing-page consultation form is hosted by Classcard. The contact section also provides direct phone, email, WhatsApp, and social links. Both branch maps load automatically and include direct directions links.

## Institute details

The Mezzeh landmark, telephone numbers, learning formats, and exam-preparation information were cross-checked against [the institute’s announcement archive](https://www.schoolandcollegelistings.com/SY/Damas/200780806628341/Iben-Sena-language-Institute--%D9%85%D8%B9%D9%87%D8%AF-%D8%A7%D8%A8%D9%86-%D8%B3%D9%8A%D9%86%D8%A7-%D9%84%D9%84%D8%BA%D8%A7%D8%AA). The email and Google Maps Plus Codes for both branches come from the supplied brief. The site asks visitors to call ahead for visiting hours.
