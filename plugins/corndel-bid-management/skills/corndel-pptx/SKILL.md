---
name: corndel-pptx
description: >
  Create, design, or populate PowerPoint presentations using the official Corndel 2026 branded template.
  Use this skill whenever Sean asks to build a slide deck, pitch deck, presentation, or add slides —
  even if the request doesn't explicitly mention "Corndel brand" or "template". Always use this skill
  for any presentation work, including quick one-off decks, internal updates, sales materials, and
  programme proposals. The skill ensures all output conforms to Corndel's visual identity:
  colour palette, typography, slide layouts, and logo placement.
---

# Corndel Branded PPTX Skill

## Critical first step

Read `/mnt/skills/public/pptx/editing.md` before doing anything else.

The master template lives on SharePoint and does not need to be uploaded manually. Search for it at the start of every session using the Microsoft 365 MCP tool:

1. Search for the current template:
   - Use `Microsoft 365:sharepoint_search` with query `Light Corndel Deck Template 2026` and fileType `pptx`
   - Pick the result from the Intranet site (`corndel.sharepoint.com/sites/Intranet`) — this is the canonical published version
   - If multiple results exist, take the most recently modified one

2. Fetch the file using the URI returned by the search:
   - Use `Microsoft 365:read_resource` with the `uri` field from the search result
   - Save the binary content to `/home/claude/template.pptx`

3. Then copy and unpack:
```bash
cp /home/claude/template.pptx /home/claude/output.pptx
python /mnt/skills/public/pptx/scripts/office/unpack.py /home/claude/output.pptx /home/claude/unpacked/
```

If the SharePoint search returns no results or the fetch fails, ask Sean to upload `Light_Corndel_Deck_Template_2026.pptx` directly — it will then be at `/mnt/user-data/uploads/Light_Corndel_Deck_Template_2026.pptx`.

**Always work from a copy. Never modify the original.**

### Install fonts for accurate QA previews

The brand fonts are bundled in this skill's assets folder. Install them once per session so LibreOffice renders previews correctly:

```bash
mkdir -p ~/.local/share/fonts
cp /mnt/skills/user/corndel-pptx/assets/*.otf ~/.local/share/fonts/
fc-cache -f ~/.local/share/fonts/
```

This only affects the PDF preview quality — the fonts are already embedded in the template and will be correct in the final .pptx regardless.

---

## Brand Design System

### Colour Palette

Values are taken directly from `ppt/theme/theme1.xml` — these are what the template actually uses. The brand guidelines PDF lists marginally different values for three colours (noted below); the template file is authoritative for PPTX generation.

#### Core palette

| Theme token | Hex (template) | Brand name | Notes |
|-------------|---------------|------------|-------|
| `dk1` | `#1C1C1C` | Warm Black | Primary text, dark backgrounds |
| `lt1` | `#F9F3EB` | Warm White | Default slide background (guidelines say `#F9F4EB` — use template value) |
| `dk2` | `#AFAFAF` | Chrome Grey | Muted text, dividers |
| `lt2` | `#E9E3D8` | Warm Grey | Subtle backgrounds (guidelines say `#E9E4D8` — use template value) |

#### Secondary palette (from gradients)

| Theme token | Hex (template) | Brand name | Pantone |
|-------------|---------------|------------|---------|
| `accent1` | `#83D1F8` | Sky | 2905 C (guidelines say `#84D1F8` — use template value) |
| `accent2` | `#FFAA86` | Coral | 163 C |
| `accent3` | `#41CDB8` | Jade | 2239 C |
| `accent4` | `#F5F79C` | Lemon | 602 C |
| `accent5` | `#438EFF` | Indigo | 2727 C |
| `accent6` | `#E6ACFC` | Lilac | 243 C |
| — | `#FFFFFF` | White | Text on dark backgrounds |

**Note on secondary colours:** These are accent colours, not background colours. The brand guidelines explicitly prohibit using secondary tones as backgrounds, and prohibit mixing tones from different gradients. Use sparingly for callout shapes or data highlights.

#### Gradients (for section divider slides only)

| Name | Description |
|------|-------------|
| Primary — Sky/Coral | Blue top to peach/coral bottom — the main Corndel gradient |
| Secondary — Jade/Lemon | Teal to yellow-green |
| Secondary — Indigo/Lilac | Blue to lilac |

Gradients are baked into the section divider layouts (slideLayout2–6). Do not recreate or apply them manually to content slides.

**Primary working palette for content slides:** `#1C1C1C` (dk1), `#F9F3EB` (lt1), `#83D1F8` (accent1/Sky), `#FFFFFF`

When setting shape fills in XML, prefer `<a:schemeClr val="accent1"/>` etc. over hardcoded hex — this ensures colours stay consistent with the theme.

### Typography

The brand uses three font variants across five distinct typographic roles:

| Role | Font | Case | Leading | Tracking | Notes |
|------|------|------|---------|----------|-------|
| **Headline** | Lost Normal | Sentence case | 85% | -3% | Large titles, section openers. Leading can go to 95% where letters run tightly |
| **Sub-head** | Lost Normal | Sentence case | 90% | -3% | Subheadings within a slide |
| **Title / section label** | Denim INK WD Semibold | ALL CAPS | 110% | 5% | The idx=14 label (e.g. "OVERVIEW"). Also used for idx=14 in the slide template |
| **Body** | Denim INK Regular / Semibold | Sentence case | 120% | 0% | All body copy |
| **Buttons & CTAs** | Denim INK WD Semibold | ALL CAPS | 120% | 5% | Not typically in PPTX context |

**Font files bundled in assets:**
- `205TF-Lost-Normal.otf` — Lost Normal (headlines)
- `DenimINK-Regular.otf` — Denim INK Regular (body)
- `DenimINK-SemiBold.otf` — Denim INK SemiBold (body, emphasis)
- `DenimINKWD-SemiBold.otf` — Denim INK WD SemiBold (section labels, titles)

When setting font names in XML: `typeface="Lost Normal"`, `typeface="Denim INK"`, `typeface="Denim INK WD"`

**Typography prohibitions from brand guidelines:**
- Do NOT use bold weight of Lost Normal (`b="1"` on Lost Normal runs)
- Do NOT use Lost Normal for body copy
- Do NOT use all caps for headlines (Lost Normal is always sentence case)
- Do NOT right-align copy
- Do NOT introduce new fonts or weights

**Font sizes (approximate — follow template placeholder sizing):**
- Headline / slide title: 36–44pt
- Sub-head: 24–32pt
- Body text: 14–18pt
- Section label (idx=14, all caps): 10–12pt

### Slide Dimensions

Non-standard widescreen: `cx="24387175" cy="13716000"` EMU (26.67" × 15"). Never resize.

**⚠️ Critical: font sizes must be doubled vs. standard slides.**

This template is exactly 2× the width of a standard PowerPoint slide (13.33"). A font size specified in XML renders at half its apparent visual weight. 28pt on this canvas looks like 14pt on a normal slide.

Always use these sizes when setting `sz=` on `<a:rPr>` elements:

| Role | Visual target | XML `sz` value |
|------|--------------|----------------|
| Slide title / large heading | ~50pt visual | `10000` (inherit layout default) |
| Section heading within content | ~28pt visual | `5600` |
| Body / supporting text | ~18pt visual | `3600` |
| Section label (idx=14, all caps) | ~11pt visual | `2200` |
| Footer / slide number | ~8pt visual | `1600` |

When in doubt, do not set `sz` at all — let the layout default (10000 = 100pt for idx=13) render at the designed visual size.

---

## Layout Reference

These are the 16 layouts in the template. Indices are python-pptx `prs.slide_layouts[N]` (0-based) — but **do not use python-pptx to add slides**. Use `add_slide.py` with the slideLayout filename instead.

| python-pptx idx | slideLayout file | Name | Best for |
|-----------------|-----------------|------|----------|
| 0 | slideLayout1.xml | `Cover_Image_v2` | Title / opening slide with hero image |
| 1 | slideLayout2.xml | `Text divider_Left aligned_Gradient_v1` | Section break — left-aligned title, gradient at bottom only. Rarely used; for sub-section breaks if needed. |
| 2 | slideLayout3.xml | `Text divider_Centred_Full gradient module_v1` | Full-bleed Sky/Coral gradient, large centred title. Bold opener — use for cover-level or keynote moments, not standard section breaks. |
| 3 | slideLayout4.xml | `Text divider_Centred_Focus_v1` | **Primary section breaker — Sky/Coral variant.** Cream background, abstract X/hourglass gradient shape, small top-left label (idx=14), centred section title (idx=13). Use for first or main sections. |
| 4 | slideLayout5.xml | `Text divider_Centred_Focus_v2` | **Primary section breaker — Jade/Lemon variant.** Same structure as v1, different gradient colour. Use for second section or to vary from v1. |
| 5 | slideLayout6.xml | `Text divider_Centred_Focus_v3` | **Primary section breaker — Indigo/Lilac variant.** Same structure as v1/v2, blue/purple gradient. Use for third section. |
| 6 | slideLayout7.xml | `Centred sub-title and body_Light` | Quote, key stat, single focused message |
| 7 | slideLayout8.xml | `Title and 2 column body_Light` | Two-column comparison or split content |
| 8 | slideLayout9.xml | `1_Title Subtitle and 2 column body_Light` | Title + subtitle + two-column body |
| 9 | slideLayout10.xml | `Title and list_Light` | Bullet list / agenda slide |
| 10 | slideLayout11.xml | `Title, body and image_Light` | Text left, image right — **most common content layout** |
| 11 | slideLayout12.xml | `1_Blank` | Has a dashed "TITLE" placeholder in edit mode. Use only for simple slides needing minimal branding. **Not recommended for complex content** — use slideLayout13 instead. |
| 12 | slideLayout13.xml | `2_Blank` | **Best canvas for complex custom slides.** Just the Corndel dot and logo — no placeholders, no dashed boxes, completely clean. Use this for multi-column layouts, card grids, dashboards. |
| 13 | slideLayout14.xml | `Title, body and 3 images with type_Light` | Three-image showcase with captions |
| 14 | slideLayout15.xml | `Get in touch_v1` | Contact / closing slide |
| 15 | slideLayout16.xml | `1_Title, body and 8 type modules_Light` | Grid of 8 content modules (brand guide style) |

**Defaults:** Cover → layout 0 / slideLayout1; Section breaks → layouts 1–5; Content → layout 10 / slideLayout11; Closing → layout 14 / slideLayout15.

---

## Placeholder Index Map

All layouts use `idx=` attributes, not `type="title"`. Reference by idx when setting text.

### Layout 10 / slideLayout11 — Title, body and image_Light ⭐ most used
| idx | Role |
|-----|------|
| 13 | Large title text (Lost Normal, 40pt+) |
| 18 | Body / supporting text |
| 10 | Picture placeholder (right column) |
| 14 | Top-left section label (small caps, e.g. "USING THE BRAND") |
| 3 | Footer (presentation title, bottom centre) |
| 4 | Slide number (bottom right, auto-increments) |

### Layout 9 / slideLayout10 — Title and list_Light
| idx | Role |
|-----|------|
| 13 | Title |
| 15 | List body |
| 14 | Top-left section label |
| 3 | Footer |
| 4 | Slide number |

### Layout 7 / slideLayout8 — Title and 2 column body_Light
| idx | Role |
|-----|------|
| 13 | Title / heading area |
| 18 | Left column body |
| 19 | Right column body |
| 14 | Top-left section label |
| 3 | Footer |
| 4 | Slide number |

### Layout 8 / slideLayout9 — 1_Title Subtitle and 2 column body_Light
| idx | Role |
|-----|------|
| 13 | Title |
| 16 | Subtitle |
| 18 | Left column body |
| 19 | Right column body |
| 14 | Top-left section label |
| 3 | Footer |
| 4 | Slide number |

### Layouts 3–5 / slideLayouts 4–6 — Centred Focus dividers (section breakers) ⭐

These are the standard section breaker slides. No representative slide exists in the template — create from layout using `add_slide.py slideLayout4.xml` etc., then add placeholder sp blocks manually.

| idx | Role |
|-----|------|
| 13 | Centred section title (default sz=6000; inherits → ~30pt visual. Do NOT override sz — let layout default render correctly) |
| 14 | Top-left section label (small caps, Denim INK WD, e.g. "PRIORITIES", "SECTION 2") |
| 3 | Footer |
| 4 | Slide number |

Rotate through v1 (Sky/Coral), v2 (Jade/Lemon), v3 (Indigo/Lilac) across sections of the same deck for visual variety.
| idx | Role |
|-----|------|
| 15 | Sub-title (centred, large) |
| 13 | Body text below |
| 18 | Supporting text |
| 14 | Top-left section label |
| 3 | Footer |
| 4 | Slide number |

### Layout 1 / slideLayout2 — Text divider_Left aligned_Gradient_v1
| idx | Role |
|-----|------|
| 13 | Large section title |
| 3 | Footer |
| 4 | Slide number |

### Layout 2–5 / slideLayout3–6 — Centred Focus dividers
| idx | Role |
|-----|------|
| 13 | Large section title |
| 14 | Top-left section label |
| 3 | Footer |
| 4 | Slide number |

### Layout 0 / slideLayout1 — Cover_Image_v2
| idx | Role |
|-----|------|
| 11 | Presentation title (large) |
| 16 | Sub-title or date/presenter |
| 17 | Image placeholder (left) |
| 18 | Image placeholder (right) |
| 10 | Image placeholder (main/hero) |

### Layout 14 / slideLayout15 — Get in touch_v1
| idx | Role |
|-----|------|
| 13 | Main heading (e.g. "Get in touch") |
| 20 | Contact name |
| 19 | Position/title |
| 18 | Email and phone |
| 14 | Top-left section label |

---

## How to Add Slides

**Critical rule:** Always duplicate an existing representative slide when one exists for the layout you need. Only create from layout when no representative slide exists.

### Slides with representatives in the template (prefer these)

| Layout needed | Duplicate this slide |
|--------------|---------------------|
| Cover (layout 0) | slide1.xml |
| Section breaker — Sky/Coral (layout 3) ⭐ | Use slideLayout4.xml directly (no representative slide) |
| Section breaker — Jade/Lemon (layout 4) | Use slideLayout5.xml directly |
| Section breaker — Indigo/Lilac (layout 5) | Use slideLayout6.xml directly |
| Title and 2 column body (layout 7) | slide4.xml |
| Blank with branding (layout 11) | slide7.xml |
| Title, body and image (layout 10) ⭐ | slide9.xml |

```bash
# Example: add a content slide (Title, body and image)
python /mnt/skills/public/pptx/scripts/add_slide.py /home/claude/unpacked/ slide9.xml
# Output tells you the <p:sldId> line to add to presentation.xml
```

Then add the printed `<p:sldId .../>` element into `/home/claude/unpacked/ppt/presentation.xml` inside `<p:sldIdLst>` at the correct position.

### Layouts without representatives — create from layout

For layouts 3–6 (Focus dividers), 8 (Title+subtitle+2col), 9 (Title+list), 13 (3-images), 14 (Get in touch), 15 (8 modules):

```bash
python /mnt/skills/public/pptx/scripts/add_slide.py /home/claude/unpacked/ slideLayoutN.xml
```

This creates an empty slide with no placeholders active. **You must then manually add `<p:sp>` blocks** for the placeholders you need, following the pattern in any existing slide's XML (e.g. slide9.xml for reference).

**Minimal placeholder sp block pattern:**
```xml
<p:sp>
  <p:nvSpPr>
    <p:cNvPr id="UNIQUE_ID" name="Text Placeholder IDX"/>
    <p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr>
    <p:nvPr><p:ph type="body" sz="quarter" idx="IDX"/></p:nvPr>
  </p:nvSpPr>
  <p:spPr/>
  <p:txBody>
    <a:bodyPr/><a:lstStyle/>
    <a:p><a:r><a:rPr lang="en-GB"/><a:t>YOUR TEXT</a:t></a:r></a:p>
  </p:txBody>
</p:sp>
```

For the slide number placeholder (idx=4), use this pattern (copied from slide9.xml):
```xml
<p:sp>
  <p:nvSpPr>
    <p:cNvPr id="UNIQUE_ID" name="Slide Number Placeholder 4"/>
    <p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr>
    <p:nvPr><p:ph type="sldNum" sz="quarter" idx="4"/></p:nvPr>
  </p:nvSpPr>
  <p:spPr/>
  <p:txBody>
    <a:bodyPr/><a:lstStyle/>
    <a:p>
      <a:fld id="{UNIQUE-GUID}" type="slidenum">
        <a:rPr lang="en-US" smtClean="0"/><a:pPr/><a:t>N</a:t>
      </a:fld>
      <a:endParaRPr lang="en-US" sz="1600"/>
    </a:p>
  </p:txBody>
</p:sp>
```

---

## Using the blank layout for complex slides

The standard template layouts (cover, content with image, section breakers, two-column) should be the **default choice** for the vast majority of slides. Only reach for the blank layout when content is genuinely too structured or multi-dimensional to fit a standard layout — for example, a three-column comparison, a multi-row data grid, or an OKR-style framework with distinct zones. If a standard layout can work, use it.

When you do need a blank canvas, use `2_Blank` (slideLayout13) — not slideLayout12. slideLayout13 has just the Corndel dot and logo; slideLayout12 has a dashed "TITLE" placeholder that clutters edit mode and conflicts with custom title shapes.

**When slideLayout13 is appropriate:**
- Three or more distinct content zones that can't map to any placeholder layout
- Card grids, comparison tables, dashboard-style content
- Slides explicitly designed to feel different from the standard template

**Section label and title on slideLayout13:** add as free shapes (no `<p:ph>`):
- Section label: `x=1371600, y=640080, cx=6000000, cy=430000` — sits to the right of the dot
- Title: start at `y=1200000` minimum to clear the dot area
- Do not include idx=14 as a placeholder — use the free shape pattern above

**EMU reference (914400 per inch):**
- Slide: 24387175 × 13716000 EMU (26.67" × 15")
- Full usable width: cx=23016575 (x=457200 to x=23473775)
- Usable height: y=1200000 (below dot) to y=12200000 (above footer)
- Three equal columns: cx≈7200000 each, gaps≈342787
- Two equal columns: cx≈11200000 each, gap≈993175
- Horizontal midpoint: x=12193587

**Font sizes follow the 2× rule** (sz=5000 for ~25pt visual title, sz=3800 for ~19pt heading, sz=3200 for ~16pt body).

**Always include idx=3 (footer) and idx=4 (slide number)** as standard placeholder sp blocks on every slide including blank layout slides.

---

## Workflow

1. Copy template and unpack (see Critical first step above)
2. Run `python /mnt/skills/public/pptx/scripts/thumbnail.py /home/claude/output.pptx` to see existing slides
3. Plan which layouts to use for each slide in the deck
4. Delete all template slides except those you'll duplicate: remove `<p:sldId>` entries from `presentation.xml`, then run `clean.py`
5. Duplicate or create slides as needed (see How to Add Slides)
6. Edit content in each `slide{N}.xml` — use the str_replace tool, not sed
7. Clean: `python /mnt/skills/public/pptx/scripts/clean.py /home/claude/unpacked/`
8. Pack: `python /mnt/skills/public/pptx/scripts/office/pack.py /home/claude/unpacked/ /home/claude/output.pptx --original /home/claude/template.pptx`
9. Render and QA: convert to images and inspect visually
10. Copy to `/mnt/user-data/outputs/`

---

## QA

```bash
# Render
python /mnt/skills/public/pptx/scripts/office/soffice.py --headless --convert-to pdf /home/claude/output.pptx
rm -f /home/claude/slide-*.jpg
pdftoppm -jpeg -r 150 /home/claude/output.pdf /home/claude/slide
ls -1 /home/claude/slide-*.jpg
```

View each slide image. Check for:
- [ ] All placeholder text replaced (no "PRESENTATION TITLE", "Lorem ipsum", "TITLE")
- [ ] No text overflow — if body text is too long, reduce font size or split across slides
- [ ] Section label (idx=14) set correctly on every content slide
- [ ] Footer (idx=3) set to presentation title on every slide
- [ ] No off-brand colours introduced
- [ ] Opening (layout 0) and closing (layout 14) slides included

**Note on visual fidelity:** If fonts were installed at the start of the session (see Critical first step), previews will render in Lost Normal and Denim INK accurately. If fonts are missing, LibreOffice falls back to system fonts — in that case, install them and re-render before judging font appearance. The actual .pptx always preserves the embedded fonts regardless.

---

## Design Rules

**Colour:**
- **Light theme is default** — `#F9F3EB` (Warm White) or `#FFFFFF` backgrounds for content slides
- **Sky `#83D1F8` (accent1)** is the primary accent for callout shapes — use `schemeClr val="accent1"` in XML
- **Dark slides** (`#1C1C1C`) — section dividers and cover only; never for content
- **No gradients on content slides** — reserved for divider layouts 1–5, baked into the layout backgrounds
- **No off-brand colours** — do not introduce colours outside the theme palette
- **No secondary colours as backgrounds** — Coral, Jade, Lemon, Indigo, Lilac are accents only

**Typography:**
- **Lost Normal is headline-only** — never use it for body copy
- **Lost Normal is never bold** — do not set `b="1"` on Lost Normal runs
- **Headlines are sentence case** — never all caps for Lost Normal text
- **idx=14 section labels are Denim INK WD Semibold, ALL CAPS** — always populate with a short category label (e.g. "OVERVIEW", "RESULTS", "NEXT STEPS")
- **Body text left-aligned** — never right-align or centre body copy

**Layout:**
- **No underlines under titles**
- **Images go in the right-column picture placeholder** (idx=10) on layout 10 — do not float free images over text
- **Photo style:** candid, confident, human — people looking off-camera preferred; avoid corporate/staged/posed/high-contrast/B&W imagery
