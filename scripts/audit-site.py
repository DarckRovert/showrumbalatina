import html as html_lib
import json
import os
import re
import sys

ERRORS = []


def check(condition: bool, msg: str):
    if not condition:
        ERRORS.append(msg)
        print(f"[FAIL] {msg}", file=sys.stderr)
    else:
        print(f"[OK]   {msg}")


def main() -> int:
    # 1. Prohibir GitHub Actions (.github/workflows) por política anti-billing $0.00
    check(not os.path.exists(".github/workflows"), "No existe .github/workflows/ (costo $0.00)")

    # 1B. Verificar .gitignore ignora assets-raw/
    with open(".gitignore", "r", encoding="utf-8") as f:
        gitignore_txt = f.read()
    check("assets-raw/" in gitignore_txt, ".gitignore excluye assets-raw/")

    # 2. Verificar package.json limpio de lucide
    with open("package.json", "r", encoding="utf-8") as f:
        pkg = json.load(f)
    deps = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {})}
    check("lucide" not in deps, "lucide eliminado de package.json")
    check("qrcode" in pkg.get("devDependencies", {}), "qrcode presente en devDependencies")

    # 3. Verificar dist/ completo, videos locales y ausencia de obsoletos
    required_files = [
        "dist/index.html",
        "dist/404.html",
        "dist/robots.txt",
        "dist/sitemap.xml",
        "dist/manifest.webmanifest",
        "dist/favicon.svg",
        "dist/apple-touch-icon.png",
        "dist/icon-192.png",
        "dist/icon-512.png",
        "dist/images/og-image.jpg",
        "dist/images/qr-showrumbalatina.svg",
        "dist/images/qr-showrumbalatina.png",
        "dist/images/hero-stage-1600.avif",
        "dist/images/hero-stage-1600.webp",
        "dist/images/hero-stage-1600.jpg",
        "dist/images/hero-stage-800.avif",
        "dist/images/hero-stage-800.webp",
        "dist/images/hero-stage-800.jpg",
    ]
    image_trios = [
        "event-wedding",
        "event-quince",
        "event-patronal",
        "event-corporate",
        "diploma-congreso",
        "banda-escenario",
        "director-elenco",
        "show-salon-luces",
        "show-pista-llena",
        "video-live-forasterito-huayno",
        "video-live-salsa-esta-distancia",
        "video-live-nido-de-amor",
        "video-live-panuelito-cumbia",
        "video-live-huayno-esos-tus-ojos",
        "video-live-gala-salon-luces",
        "video-live-balada-jesus-rojas",
        "video-live-chupaca-cumbia",
    ]
    for ev in image_trios:
        for ext in ["avif", "webp", "jpg"]:
            required_files.append(f"dist/images/{ev}.{ext}")

    for path in required_files:
        check(os.path.isfile(path) and os.path.getsize(path) > 0, f"Existe {path}")

    local_slugs = [
        "live-forasterito-huayno",
        "live-salsa-esta-distancia",
        "live-nido-de-amor",
        "live-panuelito-cumbia",
        "live-huayno-esos-tus-ojos",
        "live-gala-salon-luces",
        "live-balada-jesus-rojas",
        "live-chupaca-cumbia",
    ]
    for slug in local_slugs:
        vpath = f"dist/videos/{slug}.mp4"
        exists = os.path.isfile(vpath)
        size = os.path.getsize(vpath) if exists else 0
        check(exists and 0 < size < 20_000_000, f"Video {vpath} válido ({size / (1024 * 1024):.2f} MB < 20 MB)")

    og_size = os.path.getsize("dist/images/og-image.jpg") if os.path.isfile("dist/images/og-image.jpg") else 999999
    check(og_size < 300_000, f"og-image.jpg < 300 KB ({og_size} bytes, compatible con WhatsApp)")
    check(not os.path.exists("dist/images/og-image.png"), "No existe dist/images/og-image.png obsoleto")
    check(not os.path.exists("dist/images/.gitkeep"), "No existe dist/images/.gitkeep obsoleto")

    # 4. Verificar dist/404.html sin bucle infinito ./
    with open("dist/404.html", "r", encoding="utf-8") as f:
        html404 = f.read()
    check("url=./" not in html404 and "replace('./')" not in html404, "dist/404.html libre de bucle infinito")

    # 5. Auditar dist/index.html
    with open("dist/index.html", "r", encoding="utf-8") as f:
        html = f.read()
    html_unescaped = html_lib.unescape(html)

    check("<main" in html, "Landmark <main> presente")
    check("skip-link" in html, "Skip link presente")
    check('name="theme-color"' in html, "Meta theme-color presente")
    check("apple-touch-icon" in html, "Apple touch icon enlazado")
    check("manifest.webmanifest" in html, "Manifest PWA enlazado")
    check("og-image.jpg" in html and "og-image.png" not in html, "OpenGraph apunta a og-image.jpg (sin referencias a og-image.png)")
    check('pattern=".*\\S.*\\S.*"' in html, "Validación anti-espacios (pattern) presente en formulario")
    check("https://www.youtube.com/@BETOCANTARO4" in html, "Canal oficial YouTube @BETOCANTARO4 incluido")
    check("https://www.facebook.com/share/1FhxVgztVE/" in html, "Página oficial Facebook Artista (Jesús Rojas Ochoa) incluida")
    check("https://www.facebook.com/showrumbalatina/" not in html, "Enlace antiguo facebook.com/showrumbalatina/ eliminado de HTML")
    check("Congreso de la República" in html_unescaped, "Reconocimiento del Congreso de la República presente en HTML")
    check('"Beto"' not in html_unescaped and "'Beto'" not in html_unescaped and "“Beto”" not in html_unescaped, "Nombre formal completo sin apodo 'Beto' entrecomillado")

    hero_imgs = re.findall(r'<img\b[^>]*fetchpriority="high"[^>]*>', html, re.I)
    check(len(hero_imgs) == 1, f"Exactamente 1 imagen hero con fetchpriority='high' (encontradas: {len(hero_imgs)})")
    if hero_imgs:
        check('loading="lazy"' not in hero_imgs[0], "Imagen hero LCP NO tiene loading='lazy'")

    diploma_imgs = re.findall(r'<img\b[^>]*diploma-congreso[^>]*>', html, re.I)
    check(len(diploma_imgs) == 2, f"Exactamente 2 imágenes diploma-congreso (sección + modal; encontradas: {len(diploma_imgs)})")
    if diploma_imgs:
        check(all('loading="lazy"' in img for img in diploma_imgs), "Imágenes diploma-congreso usan loading='lazy'")
        check(all('fetchpriority="high"' not in img for img in diploma_imgs), "Imágenes diploma-congreso no compiten con LCP hero")

    qr_imgs = re.findall(r'<img\b[^>]*qr-showrumbalatina\.svg[^>]*>', html, re.I)
    check(len(qr_imgs) == 1 and 'fetchpriority="low"' in qr_imgs[0], "Imagen modal QR tiene fetchpriority='low'")

    director_imgs = re.findall(r'<img\b[^>]*director-elenco\.jpg[^>]*>', html, re.I)
    check(len(director_imgs) == 1, f"Imagen director-elenco sin duplicación en HTML (encontradas: {len(director_imgs)})")

    with open("dist/sitemap.xml", "r", encoding="utf-8") as smf:
        sitemap_txt = smf.read()
    check("2026-12-30" in sitemap_txt, "dist/sitemap.xml actualizado con lastmod 2026-12-30")

    check('id="garantia"' in html, "Sección #garantia de conversión presente en dist/index.html")
    check('id="scroll-progress"' in html, "Indicador #scroll-progress presente en dist/index.html")
    check("mobile-cta-bar" in html, "Barra sticky móvil mobile-cta-bar presente en dist/index.html")
    check("scrollspy-nav" in html, "Clase scrollspy-nav presente en dist/index.html")
    check("deferred-section" in html, "Clase deferred-section presente en dist/index.html")

    with open("index.html", "r", encoding="utf-8") as sf:
        src_clean = re.sub(r'<!--.*?-->', '', sf.read(), flags=re.S)
        src_clean = re.sub(r'<script type="application/ld\+json">.*?</script>', '', src_clean, flags=re.S)
    bare_amps = [ln.strip() for ln in src_clean.splitlines() if " & " in ln]
    check(len(bare_amps) == 0, f"Sin ampersands ' & ' sin escapar en index.html (encontrados: {len(bare_amps)})")

    blank_links = re.findall(r'<a\b[^>]*target="_blank"[^>]*>', html, re.I)
    missing_rel = [a for a in blank_links if 'rel="noopener noreferrer"' not in a]
    check(len(missing_rel) == 0, f"Todos los enlaces target='_blank' ({len(blank_links)}) tienen rel='noopener noreferrer'")

    summaries = re.findall(r'<summary\b[^>]*>.*?</summary>', html, re.I | re.S)
    bad_summaries = [s for s in summaries if re.search(r'<h[1-6]\b', s, re.I)]
    check(len(summaries) >= 6 and len(bad_summaries) == 0, f"FAQ <summary> ({len(summaries)}) sin encabezados anidados")

    dialogs = re.findall(r'<dialog\b[^>]*>', html, re.I)
    bad_dialogs = [d for d in dialogs if "role=" in d.lower() or "aria-modal" in d.lower()]
    check(len(dialogs) == 4 and len(bad_dialogs) == 0, f"Modales <dialog> nativos ({len(dialogs)}/4) sin role='dialog' ni aria-modal redundantes")

    # Verificar todos los bloques JSON-LD válidos y capturar FAQPage y MusicGroup
    ld_blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    check(len(ld_blocks) >= 3, f"Al menos 3 bloques JSON-LD presentes ({len(ld_blocks)})")
    faq_ld_questions = set()
    for idx, block in enumerate(ld_blocks, 1):
        try:
            parsed = json.loads(block)
            print(f"[OK]   JSON-LD bloque #{idx} parsea correctamente")
            if parsed.get("@type") == "FAQPage":
                for q_obj in parsed.get("mainEntity", []):
                    faq_ld_questions.add(q_obj.get("name", ""))
            elif parsed.get("@type") == "MusicGroup":
                check(bool(parsed.get("award")), "MusicGroup JSON-LD incluye propiedad 'award'")
                same_as = parsed.get("sameAs", [])
                check("https://www.facebook.com/share/1FhxVgztVE/" in same_as, "MusicGroup sameAs incluye Facebook Artista (Jesús Rojas Ochoa)")
                check("https://www.facebook.com/showrumbalatina/" not in same_as, "MusicGroup sameAs libre de facebook.com/showrumbalatina/")
                check("https://www.facebook.com/showrumbalatinahuancayo/" in same_as, "MusicGroup sameAs incluye Facebook Agrupación")
        except Exception as exc:
            check(False, f"JSON-LD bloque #{idx} inválido: {exc}")

    # 6. Verificar CSS compilado contiene no-clip subtract y scroll-margin-top
    css_files = [f for f in os.listdir("dist/assets") if f.endswith(".css")]
    check(len(css_files) == 1, "Exactamente 1 archivo CSS compilado")
    if css_files:
        with open(os.path.join("dist/assets", css_files[0]), "r", encoding="utf-8") as cf:
            css_txt = cf.read()
        check("no-clip subtract" in css_txt, "CSS compilado conserva mask ... no-clip subtract")
        check("scroll-margin-top:5rem" in css_txt or "scroll-margin-top: 5rem" in css_txt, "CSS compilado define scroll-margin-top para header fijo")
        check("scroll-target-group" in css_txt, "CSS compilado define scroll-target-group (scrollspy)")
        check("content-visibility:auto" in css_txt or "content-visibility: auto" in css_txt, "CSS compilado define content-visibility: auto")

    # 7. Verificar modules JS
    with open("src/modules/dialogs.js", "r", encoding="utf-8") as f:
        dialogs_js = f.read()
    check("strict-origin-when-cross-origin" in dialogs_js, "dialogs.js aplica referrerpolicy='strict-origin-when-cross-origin' en iframes YouTube")
    check(".pause()" in dialogs_js, "dialogs.js pausa el <video> local al cerrar modal")
    check(".play()" in dialogs_js, "dialogs.js invoca .play() en gesto de clic para video local")
    check(".replaceChildren(" in dialogs_js, "dialogs.js usa .replaceChildren() sin innerHTML vacío")
    check(".innerHTML = ''" not in dialogs_js and '.innerHTML = ""' not in dialogs_js, "dialogs.js libre de innerHTML = ''")

    with open("src/main.js", "r", encoding="utf-8") as f:
        main_js = f.read()
    check("featuredContainer.hidden" in main_js, "main.js oculta featuredContainer al filtrar categorías")
    check(".replaceChildren(" in main_js, "main.js usa .replaceChildren() sin innerHTML vacío")
    check(".innerHTML = ''" not in main_js and '.innerHTML = ""' not in main_js, "main.js libre de innerHTML = ''")
    check("startViewTransition" in main_js, "main.js usa startViewTransition para filtros de videoteca")

    with open("src/modules/quote-form.js", "r", encoding="utf-8") as f:
        vcard_js = f.read()
    check("https://www.facebook.com/share/1FhxVgztVE/" in vcard_js, "quote-form.js vCard incluye Facebook Artista actualizado")
    check("facebook.com/showrumbalatina/" not in vcard_js, "quote-form.js libre de facebook.com/showrumbalatina/")
    check("Facebook Artista: /showrumbalatina/" not in vcard_js, "quote-form.js libre de etiqueta antigua /showrumbalatina/")

    with open("src/modules/tabs.js", "r", encoding="utf-8") as f:
        tabs_js = f.read()
    check("t.tabIndex =" in tabs_js or "tab.tabIndex =" in tabs_js, "tabs.js inicializa roving tabIndex cuando falta focusGroup")

    # 8. Verificar datos JSON válidos, orden de videos y eliminación de retirados
    for jf in ["src/data/videos.json", "src/data/repertoire.json", "src/data/services.json", "src/data/faq.json"]:
        with open(jf, "r", encoding="utf-8") as f:
            data = json.load(f)
        check(isinstance(data, list) and len(data) > 0, f"{jf} válido ({len(data)} items)")

    with open("src/data/videos.json", "r", encoding="utf-8") as f:
        videos_raw = f.read()
    videos_data = json.loads(videos_raw)
    check(len(videos_data) == 15, f"Exactamente 15 videos en videos.json (encontrados: {len(videos_data)})")
    check(
        all(v.get("source") == "local" and v.get("recent") is True for v in videos_data[:8]),
        "Primeros 8 videos son locales recientes (orden recientes primero)",
    )
    check(
        all(v.get("source") == "youtube" for v in videos_data[8:]),
        "Últimos 7 videos son archivo YouTube",
    )

    with open("src/data/repertoire.json", "r", encoding="utf-8") as f:
        rep_raw = f.read()
    rep_data = json.loads(rep_raw)

    removed_terms = ["JWQlndChTpM", "cTT4IlXTg2E", "Mis 18 Años", "Y Va Pasando la Vida"]
    for term in removed_terms:
        check(term not in videos_raw, f"Eliminado '{term}' de src/data/videos.json")
        check(term not in rep_raw, f"Eliminado '{term}' de src/data/repertoire.json")
        check(term not in html_unescaped, f"Eliminado '{term}' de dist/index.html")

    for item in rep_data:
        check(item["title"] in html_unescaped, f"Paridad repertorio: '{item['title']}' presente en HTML")

    with open("src/data/faq.json", "r", encoding="utf-8") as f:
        faq_data = json.load(f)
    for item in faq_data:
        q = item["question"]
        check(q in html_unescaped and q in faq_ld_questions, f"Paridad FAQ (HTML + JSON-LD): '{q[:48]}...'")

    if ERRORS:
        print(f"\nFALLARON {len(ERRORS)} COMPROBACIONES", file=sys.stderr)
        return 1

    print("\nALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
