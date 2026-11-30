"""Render standalone localized pages from content.json using the Python standard library."""
import argparse
import json
from html import escape
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
CONTENT = json.loads((ROOT / "content.json").read_text(encoding="utf-8"))
PAGES = ("home", "contact", "privacy")
HOME_SECTIONS = ("about", "faq")
NAV_ITEMS = ("home", *HOME_SECTIONS, "contact", "privacy")
LANGUAGES = {"en": "English", "ar": "العربية", "de": "Deutsch"}
EMAIL = "ibensena1@gmail.com"
WHATSAPP = "https://wa.me/963988098416"
SOCIAL_LINKS = (
    ("instagram", "Instagram", "https://www.instagram.com/iben_sena_language_institute"),
    ("facebook", "Facebook", "https://www.facebook.com/ibn.sina.syria/"),
)
LEAD_FORM_EMBED = '''<iframe
  class="classcard-embed"
  frameborder="0"
  width="100%"
  height="1426"
  style="background: white; border: 1px solid #ccc; border-radius: 12px;"
></iframe>
<script>
  (function () {
    var iframe = document.currentScript.previousElementSibling;
    var src = new URL("https://app.classcardapp.com/forms?id=61623c4d21bdd37f9bd60a0ca8b70e09f14171175ece1b25b8ffddd4615f7d52&type=lead");
    new URLSearchParams(window.location.search).forEach(function (value, key) {
      if (!src.searchParams.has(key)) src.searchParams.set(key, value);
    });
    iframe.src = src.toString();
  })();
</script>'''
PHONE = (("+963 988 098 416", "+963988098416"),
         ("011 663 1163", "+963116631163"),
         ("011 663 1090", "+963116631090"))

BRANCHES = (
    {"name": "branch", "map_address": "G757+34R, Damascus, Syria",
     "landmark": "address", "phone": PHONE},
    {"name": "secondBranch", "map_address": "F7X3+G7J, Damascus, Syria"},
)

ICONS = {
    "logo": '<path d="M3 5.5c3.7-1 6.7-.2 9 2.2 2.3-2.4 5.3-3.2 9-2.2v12c-3.6-.9-6.6-.1-9 2.2-2.4-2.3-5.4-3.1-9-2.2z"/><path d="M12 7.7v12M6 9.2c1.2 0 2.2.3 3 1m-3 2.1c1.2 0 2.2.3 3 1m9-4.1c-1.2 0-2.2.3-3 1m3 2.1c-1.2 0-2.2.3-3 1"/>',
    "arrow": '<path d="M4 12h15m-6-6 6 6-6 6"/>',
    "external": '<path d="M6 18 18 6M8 6h10v10"/>',
    "down": '<path d="m6 9 6 6 6-6"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a15 15 0 0 1 0 18 15 15 0 0 1 0-18Z"/>',
    "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
    "pin": '<path d="M19 10c0 5-7 10-7 10S5 15 5 10a7 7 0 1 1 14 0Z"/><circle cx="12" cy="10" r="2.2"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "monitor": '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8m-4-4v4"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="m8 12 2.5 2.5L16 9"/>',
    "chat": '<path d="M20.5 11.5a8.5 8.5 0 0 1-8.5 8.5c-1.4 0-2.6-.3-3.7-.8L4 20l.9-4a8.5 8.5 0 1 1 15.6-4.5Z"/><path d="M8.5 9.5h7m-7 4h5"/>',
    "phone": '<path d="M20 15v3a2 2 0 0 1-2 2C10 20 4 14 4 6a2 2 0 0 1 2-2h3l1 5-2 1a12 12 0 0 0 6 6l1-2z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "wa": '<path d="M21 11.8a9 9 0 0 1-13.2 8L3 21l1.2-4.6A9 9 0 1 1 21 11.8Z"/><path d="M9 7.8c-.9 0-1.6 1-1.6 2.1 0 2.5 3.5 6.1 6.1 6.1 1.2 0 2.1-.8 2.1-1.7l-2.1-1.2-.9.9a7.1 7.1 0 0 1-3-3l.8-.8z"/>',
    "instagram": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.7" r="1" fill="currentColor" stroke="none"/>',
    "facebook": '<path fill="currentColor" stroke="none" d="M14 22v-9h3l.5-3.5H14V7.3c0-1 .3-1.8 1.8-1.8H18V2.4c-.4-.1-1.5-.2-2.9-.2-3 0-5 1.8-5 5.1v2.2H7V13h3.1v9H14Z"/>',
}


def icon(name):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


def route(language, page):
    prefix = "" if language in ("en", "x-default") else f"{language}/"
    return prefix + ("" if page == "home" else f"{page}/")


def links_to(language, page, target_language, target_page):
    depth = len(route(language, page).strip("/").split("/")) if route(language, page) else 0
    return ("../" * depth + route(target_language, target_page)) or "./"


def render(language, page, origin):
    t = CONTENT[language]
    index = PAGES.index(page)
    direction = "rtl" if language == "ar" else "ltr"
    depth = route(language, page).count("/")
    assets = "../" * depth + "assets/"
    title = f'{t["titles"][index]} | {t["brand"]}'
    description = t["descriptions"][index]

    def href(target, lang=language):
        if target in (*HOME_SECTIONS, "get-started"):
            home = "" if page == "home" and lang == language else links_to(language, page, lang, "home")
            return f"{home}#{target}"
        return links_to(language, page, lang, target)

    def brand():
        return (f'<a class="brand" href="{href("home")}"><span class="brand-icon">{icon("logo")}</span>'
                f'<span><strong>{t["brand"]}</strong><small>{t["brandSub"]}</small></span></a>')

    def button(label, url, glyph="arrow", style="primary"):
        return f'<a class="button {style}" href="{escape(url)}">{t[label]}{icon(glyph)}</a>'

    def consultation(style=""):
        return button("consultation", href("get-started"), "down", f"primary consultation {style}".strip())

    def socials():
        links = "".join(
            f'<a href="{url}" target="_blank" rel="noopener noreferrer" aria-label="{name}">'
            f'{icon(glyph)}</a>' for glyph, name, url in SOCIAL_LINKS
        )
        return f'<div class="social-block"><p>{t["follow"]}</p><div class="social-links">{links}</div></div>'

    def current(value):
        return f' aria-current="{value}"' if value else ""

    def nav_items(pages):
        return "".join(
            f'<a href="{href(key)}"{current("page" if key == page else "")}>'
            f'{t["nav"][NAV_ITEMS.index(key)]}</a>' for key in pages
        )

    lang_links = "".join(
        f'<a href="{href(page, lang)}" lang="{lang}" hreflang="{lang}" data-language="{lang}"'
        f'{current("true" if language == lang else "")}>{name}</a>'
        for lang, name in LANGUAGES.items() if lang != "en"
    )
    language_switch = f'''<details class="language">
      <summary aria-label="{t["language"]}">{icon("globe")} <span>{language.upper()}</span>{icon("down")}</summary>
      <div class="language-options">{lang_links}</div>
    </details>'''

    def intro(tag, heading, copy=""):
        extra = f'<p class="lead">{t[copy]}</p>' if copy else ""
        return (f'<section class="page-intro"><div class="shell"><p class="eyebrow">{t[tag]}</p>'
                f'<h1>{t[heading]}</h1>{extra}</div></section>')

    def value_cards():
        return "".join(
            f'<article class="value-card" data-reveal><span class="feature-icon">{icon(glyph)}</span>'
            f'<h3>{name}</h3><p>{detail}</p></article>'
            for glyph, (name, detail) in zip(("chat", "monitor", "check"), t["cards"])
        )

    def faq():
        return "".join(
            f'<details class="faq-item"><summary>{question}{icon("plus")}</summary><p>{answer}</p></details>'
            for question, answer in t["questions"]
        )

    def maps():
        cards = []
        for branch in BRANCHES:
            name = t[branch["name"]]
            map_address = branch["map_address"]
            query = quote(map_address, safe="")
            directions = f"https://www.google.com/maps/dir/?api=1&amp;destination={query}"
            source = f"https://maps.google.com/maps?q={query}&amp;hl={language}&amp;z=17&amp;output=embed"
            landmark = f'<p>{t[branch["landmark"]]}</p>' if "landmark" in branch else ""
            phones = "".join(f'<a dir="ltr" href="tel:{number}">{label}</a>' for label, number in branch.get("phone", ()))
            phone_links = f'<div class="branch-phones">{phones}</div>' if phones else ""
            map_title = t["mapTitle"].format(branch=name)
            cards.append(f'''<article class="branch">
              <div class="branch-info">
                <div><span class="feature-icon">{icon("pin")}</span>
                  <h3>{name}</h3>{landmark}<p><bdi dir="ltr">{map_address}</bdi></p>
                  <p class="hours">{icon("clock")}{t["hours"]}</p>{phone_links}
                </div>
                <a class="text-link" href="{directions}">{t["directions"]}{icon("external")}</a>
              </div>
              <iframe class="map" src="{source}" title="{map_title}" loading="lazy"
                referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
            </article>''')
        return f'<div class="branch-grid">{"".join(cards)}</div>'

    def visit():
        return f'''<section class="section visit" id="visit"><div class="shell">
          <p class="eyebrow">{t["visitTag"]}</p><h2>{t["visitHeading"]}</h2>
          <p class="lead section-lead">{t["visitCopy"]}</p>{maps()}
        </div></section>'''

    def contact_cta():
        return f'''<section class="section cta"><div class="shell cta-panel">
          <div><p class="eyebrow">{t["contactTag"]}</p><h2>{t["contactHeading"]}</h2><p>{t["contactCopy"]}</p></div>
          <div class="cta-actions">{button("whatsapp", WHATSAPP, "wa", "white")}{socials()}</div>
        </div></section>'''

    if page == "home":
        facts = "".join(f'<li><span class="feature-icon">{icon(glyph)}</span><span><strong>{name}</strong><small>{detail}</small></span></li>'
                        for glyph, (name, detail) in zip(("clock", "monitor", "check"), t["facts"]))
        body = f'''<section class="hero"><div class="shell hero-grid">
          <div class="hero-content">
            <p class="location-tag">{icon("pin")}{t["locationTag"]}</p>
            <h1>{t["heroStart"]} <em>{t["heroEnd"]}</em></h1>
            <p class="lead">{t["heroCopy"]}</p>
            <div class="actions">{consultation()}{button("explore", "#approach", "down", "outline")}</div>
            <p class="hero-proof">{t["heroProof"]}</p>
          </div>
          <figure class="hero-image">
            <img src="{assets}berlin.webp" alt="{t["photoAlt"]}" width="880" height="1100" fetchpriority="high">
            <figcaption><span class="photo-icon">{icon("pin")}</span><span><strong>{t["photoPlace"]}</strong><small>{t["photoCaption"]}</small></span></figcaption>
          </figure>
        </div></section>
        <section class="facts"><div class="shell"><ul data-reveal>{facts}</ul></div></section>
        <section class="section approach" id="approach"><div class="shell">
          <div class="section-heading"><p class="eyebrow">{t["whyTag"]}</p><h2>{t["whyHeading"]}</h2>
          <p class="lead section-lead">{t["whyCopy"]}</p></div><div class="values">{value_cards()}</div>
        </div></section>
        <section id="about" class="about-band" tabindex="-1"><div class="shell about-grid"><div><p class="eyebrow">{t["aboutTag"]}</p><h2>{t["aboutHeading"]}</h2></div>
          <div><p>{t["aboutCopy"]}</p><p>{t["aboutExtra"]}</p>{consultation()}</div></div></section>
        {visit()}
        <section id="faq" class="section faq-section" tabindex="-1"><div class="shell faq-grid">
          <div><p class="eyebrow">{t["faqTag"]}</p><h2>{t["faqHeading"]}</h2></div><div class="questions">{faq()}</div>
        </div></section>
        <section id="get-started" class="section lead-section" tabindex="-1" aria-labelledby="lead-heading">
          <div class="shell">
            <div class="section-heading"><h2 id="lead-heading">{t["leadHeading"]}</h2>
              <p class="lead section-lead">{t["leadCopy"]}</p>
              <a class="text-link lead-alternative" href="{WHATSAPP}">{icon("wa")}{t["leadWhatsApp"]}</a>
            </div>
            <div class="lead-card" data-frame-title="{t["leadFormTitle"]}">
{LEAD_FORM_EMBED}
            </div>
          </div>
        </section>{contact_cta()}'''
    elif page == "contact":
        body = f'''{intro("contactTag", "contactHeading", "contactCopy")}
          <section class="section inquiry" id="inquiry"><div class="shell inquiry-grid">
            <div>{button("whatsapp", WHATSAPP, "wa")}<div class="contact-lines">
            <a href="tel:{PHONE[0][1]}">{icon("phone")}<bdi>{PHONE[0][0]}</bdi></a>
            <a href="mailto:{EMAIL}">{icon("mail")}<bdi>{EMAIL}</bdi></a>
            <a href="#visit">{icon("pin")}{t["locationsLink"]}</a></div>{socials()}</div>
            <div class="form-card"><h2>{t["messageHeading"]}</h2>
              <form data-email="{EMAIL}" data-subject="{t["emailSubject"]}" data-success="{t["emailReady"]}">
                <label for="name">{t["name"]}</label><input id="name" name="name" autocomplete="name" required maxlength="120">
                <label for="email">{t["email"]}</label><input id="email" name="email" type="email" autocomplete="email" required maxlength="200">
                <label for="message">{t["message"]}</label><textarea id="message" name="message" rows="4" required maxlength="1000"></textarea>
                <p id="form-help">{t["emailHelp"]}</p>
                <button class="button primary" type="submit" aria-describedby="form-help" disabled>{t["emailAction"]}{icon("arrow")}</button>
                <p class="status" role="status"></p>
              </form>
            </div>
          </div></section>{visit()}'''
    else:
        sections = "".join(f'<section><h2>{heading}</h2><p>{copy}</p></section>' for heading, copy in t["privacyCopy"])
        body = f'''{intro("privacyTag", "privacyHeading")}
        <div class="shell section legal">{sections}<p>{t["privacyContact"]} <a href="mailto:{EMAIL}">{EMAIL}</a></p></div>'''

    url = f"{origin}/{route(language, page)}" if origin else ""
    alternate_links = "".join(f'<link rel="alternate" hreflang="{code}" href="{origin}/{route(code, page)}">'
                              for code in (*LANGUAGES, "x-default") if origin)
    metadata = (
        f'<link rel="canonical" href="{url}">{alternate_links}<meta property="og:url" content="{url}">'
        if origin else ""
    )
    image = f"{origin}/assets/berlin.webp" if origin else f"{assets}berlin.webp"
    schema = {"@context": "https://schema.org", "@type": "EducationalOrganization",
              "name": "Iben Sena Language Institute", "alternateName": "معهد ابن سينا للغات",
              "telephone": PHONE[0][1], "email": EMAIL, "foundingDate": "2007",
              "sameAs": [url for _, _, url in SOCIAL_LINKS],
              "address": {"@type": "PostalAddress", "streetAddress": t["address"],
                          "addressLocality": t["city"], "addressCountry": "SY"},
              "location": [{"@type": "Place", "name": t[branch["name"]],
                            "address": branch["map_address"]} for branch in BRANCHES]}
    if origin:
        schema["url"] = f"{origin}/{route(language, 'home')}"
    schema_html = f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>' if page == "home" else ""
    locale = {"en": "en_US", "ar": "ar_SY", "de": "de_DE"}[language]
    remember = ' data-default-home' if language == "en" and page == "home" else ""
    return f'''<!doctype html>
<html lang="{language}" dir="{direction}"{remember}>
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description)}">
  <meta name="theme-color" content="#d4e2ef">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="{locale}">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:image" content="{image}">
  <meta property="og:image:alt" content="{t["photoAlt"]}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{escape(title)}">
  <meta name="twitter:description" content="{escape(description)}">
  <meta name="twitter:image" content="{image}">
  <meta name="twitter:image:alt" content="{t["photoAlt"]}">
  {metadata}
  {schema_html}
  <link rel="icon" href="{assets}mark.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{assets}style.css">
  <script src="{assets}main.js" defer></script>
</head>
<body>
  <a class="skip" href="#main">{t["skip"]}</a>
  <header class="site-header"><div class="shell header-inner">
    {brand()}
    <nav class="desktop-nav" aria-label="{t["menu"]}">{nav_items(NAV_ITEMS[:-1])}</nav>
    <div class="header-controls">{language_switch}{consultation("header-cta")}
      <details class="mobile-menu"><summary aria-label="{t["menu"]}">{icon("menu")}</summary>
        <nav aria-label="{t["menu"]}">{nav_items(NAV_ITEMS[:-1])}</nav>
      </details>
    </div>
  </div></header>
  <main id="main" tabindex="-1">{body}</main>
  <footer class="footer"><div class="shell">
    <div class="footer-top"><div>{brand()}<p>{t["footerCopy"]}</p></div>
      <nav aria-label="{t["menu"]}">{nav_items(NAV_ITEMS[1:])}</nav>
      {socials()}
    </div>
    <div class="footer-bottom"><span>© <span data-year>2026</span> {t["brand"]}</span><a dir="ltr" href="mailto:{EMAIL}">{EMAIL}</a></div>
  </div></footer>
  <a class="whatsapp-float" href="{WHATSAPP}" aria-label="{t["whatsapp"]}" title="{t["whatsapp"]}">{icon("wa")}</a>
</body>
</html>
'''


def section_redirect(language, section):
    direction = "rtl" if language == "ar" else "ltr"
    label = escape(CONTENT[language]["nav"][NAV_ITEMS.index(section)])
    destination = f'{links_to(language, section, language, "home")}#{section}'
    return f'''<!doctype html>
<html lang="{language}" dir="{direction}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex">
  <meta http-equiv="refresh" content="0; url={destination}">
  <title>{label}</title>
</head>
<body><main><p><a href="{destination}">{label}</a></p></main></body>
</html>
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--origin", default="", help="Published origin for canonical URLs and social images")
    args = parser.parse_args()
    for language in LANGUAGES:
        for page in PAGES:
            folder = DIST / route(language, page)
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "index.html").write_text(render(language, page, args.origin.rstrip("/")), encoding="utf-8")
        for section in HOME_SECTIONS:
            folder = DIST / route(language, section)
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "index.html").write_text(section_redirect(language, section), encoding="utf-8")


if __name__ == "__main__":
    main()
