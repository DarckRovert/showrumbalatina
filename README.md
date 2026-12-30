# Show Rumba Latina — Sitio Web Oficial (v4.1.2)

Portal web de alto alcance, conversión y difusión audiovisual para la agrupación musical **Show Rumba Latina** (Huancayo, Perú), bajo la dirección de **Jesús Alberto Rojas Ochoa**.

👉 **Sitio en vivo:** [https://showrumbalatina.github.io/](https://showrumbalatina.github.io/)

---

## 🎵 Información Verificada de la Agrupación
* **Director General y Voz Principal:** Jesús Alberto Rojas Ochoa.
* **Reconocimiento Institucional (2026):** Diploma de Reconocimiento otorgado por la **Oficina de Enlace con los Gobiernos Regionales y Locales del Congreso de la República** en el marco del *I Encuentro Interprovincial de Músicos y Cultores de la Región Junín* (26 de febrero de 2026, Auditorio de la Municipalidad Provincial de Huancayo).
* **Trayectoria Documentada:** +15 años (registros verificados desde 2011 hasta shows recientes 2026).
* **Sede y Cobertura:** Huancayo Metropolitano, Valle del Mantaro (El Tambo, Chilca, Jauja, Concepción, Chupaca), Región Junín / Selva Central y giras a nivel nacional.
* **Contacto Directo / WhatsApp:** `+51 964 966 904`.
* **Canales Oficiales:**
  * [Facebook Agrupación: /showrumbalatinahuancayo/](https://www.facebook.com/showrumbalatinahuancayo/)
  * [Facebook Artista (Jesús Rojas Ochoa)](https://www.facebook.com/share/1FhxVgztVE/)
  * [Instagram: @showrumbalatina](https://www.instagram.com/showrumbalatina/)
  * [YouTube: @BETOCANTARO4](https://www.youtube.com/@BETOCANTARO4) (7 presentaciones históricas embebidas)
* **5 Géneros Verificados:** Cumbia de antología y actual, Salsa & Merengue, Santiago & Folclore del Mantaro, Rock en Español & Hora Loca, y Boleros & Clásicos del Recuerdo (*Camino del Puente*, *Intruso Corazón*, *Loco por ti*, baladas y clásicos románticos en vivo).

---

## 🚀 Arquitectura v4.1.2 & Estándares Web Modernos ($0.00 Permanente)
* **Estándares Modern Web Guidance (`legacy-scan`: 0 hallazgos):**
  * **DOM seguro (`replaceChildren()`):** Cero `.innerHTML = ''` en `src/` (compatible con Trusted Types).
  * **View Transitions en Videoteca:** `document.startViewTransition` con `view-transition-class: video-card` al filtrar categorías (respetando `prefers-reduced-motion`).
  * **Renderizado diferido (`content-visibility: auto`):** Aplicado a secciones bajo el pliegue (`.deferred-section` con `contain-intrinsic-size: auto none auto 720px`), excluyendo `#inicio` y `#envivo`.
  * **Scrollspy nativo (`scroll-target-group: auto`):** Menú principal y móvil sincronizan `:target-current` + `aria-current` con fallback `IntersectionObserver` aislado por contenedor `<nav>` (`src/modules/scrollspy.js`).
* **Conversión & Confianza Orientada a Contratos:** Hero magnético (*Agenda Abierta 2026*, CTAs directos `Consultar Mi Fecha Ahora` + `WhatsApp Directo` + 3 micro-garantías), paquete destacado `Matrimonios y Bodas de Gala`, nueva sección **`#garantia`** (*¿Por Qué Elegirnos?*, *Reserva en 3 Pasos* y banner CTA), chips rápidos de ocasión sincronizados bidireccionalmente con `#event-type` y tarjetas de servicios, **barra sticky móvil** (`Llamar` + `Cotizar por WhatsApp`) y botón flotante escritorio con etiqueta visible.
* **Indicador de Progreso de Scroll:** Barra `#scroll-progress` dorada impulsada por `animation-timeline: scroll(root block)` (solo compositor, respetando `prefers-reduced-motion`).
* **Hero Editorial Split & Galería Real:** Fotografía real de la orquesta completa (`banda-escenario`) en el Hero con reproducción rápida del estreno *Forasterito*, retrato real del director y vocalistas (`director-elenco`) en `#nosotros`, y galería clicable de **3 fotografías oficiales distintas** (`banda-escenario`, `show-salon-luces`, `show-pista-llena`) en `AVIF / WebP / JPG` con visor `<dialog id="photo-modal" closedby="any">`.
* **Videoteca Mixta (15 Videos, recientes primero):** 8 grabaciones recientes en vivo optimizadas en `public/videos/*.mp4` (`848×480`, H.264 `+faststart`, AAC `112k`, **`57.87 MB` total**, con posters `AVIF/WebP/JPG`) + 7 videos históricos de `@BETOCANTARO4` (`2018 → 2011`). Estrenos recientes: *Forasterito* (huayno, voz principal) y *Esta Distancia* (salsa al aire libre). Los temas *Mis 18 Años* y *Y Va Pasando la Vida* fueron retirados del sitio y datos.
  * Al filtrar (`Recientes (8)`, `Show Completo`, `Voces Invitadas`, `Jesús Rojas & Boleros`), la tarjeta destacada se oculta automáticamente para evitar duplicados.
  * El modal `<dialog id="video-modal" closedby="any">` reproduce videos locales con `<video controls playsinline preload="metadata">` (iniciando `.play()` dentro del gesto de clic para compatibilidad iOS/Safari y ejecutando `.pause()` + `load()` al cerrar) e incrusta YouTube vía `youtube-nocookie.com` con `referrerpolicy="strict-origin-when-cross-origin"`.
* **Originales protegidos (`assets-raw/`):** Los 11 archivos crudos recibidos (incluyendo el duplicado recortado `6.22.34 PM.mp4`, archivado sin publicar) residen en `assets-raw/`, excluido en `.gitignore` para no inflar el historial Git.
* **4 Modales `<dialog>` nativos:** Reproductor de video (`#video-modal`), Código QR (`#qr-modal`), Diploma del Congreso (`#diploma-modal`) y Visor Fotográfico (`#photo-modal`), todos con `closedby="any"` y fallback de light dismiss para Safari.
* **Repertorio Accesible (`tabs`):** Pestañas en una sola fila con `focusgroup="tablist nomemory"`, bordes difuminados por scroll, paneles `hidden="until-found"` con `beforematch` y fallback de teclado para Safari/Firefox.
* **Cotizador Inteligente & Kit Viral:** Fecha mínima en zona horaria `America/Lima`, formato `es-PE`, validación `:user-invalid` sincronizada con `aria-invalid`, descarga de contacto `.vcf` (vCard), botón Web Share y Código QR SVG/PNG imprimible (`errorCorrectionLevel: 'H'`).
* **SEO Técnico:** Triple bloque JSON-LD (`MusicGroup`, `FAQPage`, `VideoObject`), `og-image.jpg` (`99 KB`, < 300 KB para WhatsApp/Facebook), `robots.txt`, `sitemap.xml` (`lastmod: 2026-12-30`), `manifest.webmanifest`, iconos PWA (`180/192/512`) y `404.html` seguro.
* **Soberanía Anti-Billing ($0.00):** Sin `.github/workflows/`; compilación local en CPU y despliegue directo por CLI (`gh-pages`).

---

## 📁 Estructura del Proyecto
```text
showrumbalatina.github.io/
├── index.html                  # Documento principal (Hero split, videoteca, galería, 4 <dialog>)
├── package.json                # Scripts Vite + gh-pages (org -> main, origin -> gh-pages)
├── tailwind.config.js          # Paleta obsidian/gold y fuentes Outfit / Playfair Display
├── vite.config.js              # base: './' para compatibilidad universal en GitHub Pages
├── assets-raw/                 # (gitignored) 11 archivos originales de WhatsApp
├── public/
│   ├── 404.html, robots.txt, sitemap.xml, manifest.webmanifest
│   ├── favicon.svg, apple-touch-icon.png, icon-192.png, icon-512.png
│   ├── images/                 # Fotos reales, posters video-live-*, diploma, ambientación, OG, QR
│   └── videos/                 # 8 MP4 H.264 +faststart AAC 112k (57.87 MB total)
├── scripts/
│   ├── process-media.py        # Pipeline ffmpeg reproducible para videos + fotos/posters AVIF/WebP/JPG
│   ├── audit-site.py           # Auditoría integral local sobre dist/, JSON, SEO, a11y y regresiones
│   ├── generate-qr.mjs         # Generador de códigos QR SVG/PNG (ECC H)
│   ├── process-assets.py       # Procesamiento previo de ambientación/diploma/OG (Pillow)
│   └── generate-images.py      # Generador legado de imágenes base
└── src/
    ├── main.js                 # Inicialización, videoteca dual, filtros sin duplicados y servicios
    ├── style.css               # Estilos editoriales, glass-card, editorial-frame, scroll motion y tabs
    ├── data/                   # videos.json (15), repertoire.json (5), services.json (4), faq.json (6)
    └── modules/                # dialogs.js, tabs.js, quote-form.js, share-qr.js, accordion-motion.js, scrollspy.js
```

---

## 🛠️ Comandos de Desarrollo y Despliegue (PowerShell)
```powershell
# Instalar dependencias reproducibles
npm ci

# Servidor local de desarrollo
npm run dev

# Reprocesar videos MP4 y fotos/posters reales desde assets-raw/ (requiere ffmpeg en PATH)
python -B scripts/process-media.py

# Regenerar códigos QR SVG/PNG (1000x1000, ECC H)
npm run generate:qr

# Compilar y ejecutar auditoría automatizada local
npm run build; python -B scripts/audit-site.py

# Verificar 0 patrones legados con Modern Web Guidance
npx.cmd -y modern-web-guidance@latest legacy-scan src --json
npx.cmd -y modern-web-guidance@latest legacy-scan index.html --json

# Vista previa local del build de producción
npm run preview

# Desplegar a showrumbalatina.github.io (rama main en remoto org)
npm run deploy

# Desplegar en ambos repositorios (org/main + respaldo origin/gh-pages)
npm run deploy:all
```

---

## 📜 Historial de Versiones
* **`v4.1.2`:** Enlace y etiqueta de Facebook Artista actualizados a la página oficial de Jesús Alberto Rojas Ochoa (`https://www.facebook.com/share/1FhxVgztVE/`) en HTML, JSON-LD, vCard, `sitemap.xml`, auditoría y docs.
* **`v4.1.1` (`a56629c`):** Chips rápidos de ocasión sincronizados bidireccionalmente con `#event-type` y tarjetas de servicios; fallback `scrollspy` aislado por `<nav>` y cabecera de imágenes unificada.
* **`v4.1` (`3ff6022`):** `replaceChildren()` (0 hallazgos `legacy-scan`), View Transitions en filtros de videoteca, `content-visibility: auto` bajo el pliegue y Scrollspy nativo (`scroll-target-group`).
* **`v4.0` (`fa2d28b`):** Nuevos videos *Forasterito* (estreno destacado) y *Esta Distancia* (salsa al aire libre) — 15 videos totales (`57.87 MB`), sección `#garantia` (*Reserva en 3 Pasos*), Hero comercial y barra sticky móvil.
* **`v3.0` (`2a4f90f`):** Integración de 6 videos recientes, fotos reales (`banda-escenario`, `director-elenco`, `show-salon-luces`, `show-pista-llena`), galería lightbox `<dialog id="photo-modal">`, filtro sin duplicados y retiro de *Mis 18 Años* / *Y Va Pasando la Vida*.
* **`v2.2.1` (`1a94e64`):** Diploma del Congreso de la República (2026), `scroll-margin-top`, HTML5 `&amp;`, `fetchpriority="low"` en modal QR y metadatos SEO.

---

## 📸 Créditos Fotográficos
Las fotografías reales en escenario, los 8 videos recientes y el Diploma del Congreso de la República pertenecen a **Show Rumba Latina**. Las fotografías atmosféricas complementarias provienen de **Wikimedia Commons** bajo licencias abiertas (`CC0`, `CC BY 2.0`, `CC BY 4.0`, `CC BY-SA 4.0`). Consulta el detalle en [public/images/README.md](public/images/README.md).
