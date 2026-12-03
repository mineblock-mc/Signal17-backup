---
name: "Signal 17 校园信号站"
description: "A bilingual family field guide to checking the original school notice before forwarding it."
colors:
  blue: "#244bc2"
  blue-dark: "#183998"
  focus: "#153da2"
  poster-blue: "#365dc9"
  date-yellow: "#ffc955"
  why-cover: "#f8e6a9"
  why-edge: "#ddcc91"
  why-shade: "#886b26"
  facts-cover: "#d9e5f7"
  facts-edge: "#bdcde4"
  facts-shade: "#3d5a8a"
  practice-cover: "#e8def1"
  practice-edge: "#d3c5df"
  practice-shade: "#745d87"
  action-cover: "#cfe7d9"
  action-edge: "#afcfbf"
  action-shade: "#3e6958"
  paper: "#faf9f4"
  sheet: "#fffef9"
  band: "#f0f2eb"
  line: "#d7dbd6"
  ink: "#182c38"
  muted: "#526069"
  reverse: "white"
typography:
  display:
    fontFamily: 'Bricolage, "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif'
    fontSize: "clamp(60px, 6.7vw, 96px)"
    fontWeight: 800
    lineHeight: 0.97
    letterSpacing: "-.04em"
    fontVariation: '"opsz" 80'
  display-zh:
    fontFamily: 'Bricolage, "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif'
    fontSize: "clamp(25px, 2.4vw, 37px)"
    fontWeight: 740
    lineHeight: 1.45
    letterSpacing: ".018em"
  display-narrow:
    fontFamily: 'Bricolage, "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif'
    fontSize: "clamp(47px, 15.25vw, 55px)"
    fontWeight: 800
    lineHeight: 0.95
    letterSpacing: "-.04em"
    fontVariation: '"opsz" 80'
  headline:
    fontFamily: 'Bricolage, "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif'
    fontSize: "clamp(34px, 4.2vw, 64px)"
    fontWeight: 770
    lineHeight: 1.05
    letterSpacing: "-.04em"
  chapter-title:
    fontFamily: 'Bricolage, "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif'
    fontSize: "clamp(32px, 3.5vw, 54px)"
    fontWeight: 770
    lineHeight: 1.05
    letterSpacing: "-.04em"
  subhead:
    fontFamily: 'Bricolage, "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif'
    fontSize: "clamp(25px, 2.4vw, 35px)"
    fontWeight: 770
    lineHeight: 1.15
    letterSpacing: "-.03em"
  title:
    fontFamily: 'Bricolage, "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif'
    fontSize: "clamp(19px, 1.65vw, 25px)"
    fontWeight: 760
    lineHeight: 1.15
    letterSpacing: "-.035em"
  body:
    fontFamily: '"Public Sans", "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif'
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.65
  body-zh:
    fontFamily: '"Public Sans", "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif'
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.78
  action:
    fontFamily: '"Public Sans", "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif'
    fontSize: "15px"
    fontWeight: 650
    lineHeight: 1.35
  label:
    fontFamily: '"Public Sans", "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif'
    fontSize: "14px"
    fontWeight: 600
    lineHeight: 1.5
  caption:
    fontFamily: '"Public Sans", "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif'
    fontSize: "12px"
    fontWeight: 550
    lineHeight: 1.5
  quiz-position:
    fontFamily: '"Public Sans", "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif'
    fontSize: "14px"
    fontWeight: 650
    lineHeight: 1.5
rounded:
  box: "4px"
  inset: "5px"
  choice: "6px"
  control: "7px"
  sheet: "8px"
  folio: "15px"
  circle: "50%"
spacing:
  pair-gap: ".55em"
  action-icon-gap: "9px"
  choice-gap: "9px"
  shelf-gap: "16px"
  shelf-gap-compact: "12px"
  shelf-gap-phone: "10px"
  sheet-inset: "clamp(18px, 2.5vw, 34px)"
  sheet-before: "22px"
components:
  button-primary: {backgroundColor: "{colors.blue}", textColor: "{colors.reverse}", typography: "{typography.action}", rounded: "{rounded.control}", padding: "11px 19px"}
  button-primary-hover: {backgroundColor: "{colors.blue-dark}"}
  button-secondary: {backgroundColor: "{colors.paper}", textColor: "{colors.ink}", rounded: "{rounded.control}", padding: "11px 19px"}
  button-secondary-hover: {backgroundColor: "#ebefe7"}
  button-quiet: {backgroundColor: "transparent", textColor: "{colors.muted}", padding: "3px 0"}
  link-film: {textColor: "{colors.ink}", typography: "{typography.label}"}
  nav-link: {textColor: "{colors.muted}", typography: "{typography.label}"}
  nav-link-current: {textColor: "{colors.blue}"}
  language-toggle: {backgroundColor: "transparent", textColor: "{colors.ink}", rounded: "{rounded.control}", padding: "0 12px"}
  language-menu: {backgroundColor: "{colors.sheet}", rounded: "{rounded.sheet}", padding: "5px"}
  chapter-cover-why: {backgroundColor: "{colors.why-cover}", textColor: "{colors.ink}", rounded: "{rounded.control}", padding: "16px 19px 17px"}
  chapter-cover-facts: {backgroundColor: "{colors.facts-cover}", textColor: "{colors.ink}", rounded: "{rounded.control}", padding: "16px 19px 17px"}
  chapter-cover-practice: {backgroundColor: "{colors.practice-cover}", textColor: "{colors.ink}", rounded: "{rounded.control}", padding: "16px 19px 17px"}
  chapter-cover-action: {backgroundColor: "{colors.action-cover}", textColor: "{colors.ink}", rounded: "{rounded.control}", padding: "16px 19px 17px"}
  folio: {rounded: "{rounded.folio}", padding: "0 9px"}
  disclosure: {textColor: "{colors.ink}", padding: "17px 0"}
  calendar-entry: {backgroundColor: "#eef2f9", textColor: "{colors.ink}", rounded: "{rounded.box}", padding: "13px 15px"}
  calendar-crop: {backgroundColor: "{colors.sheet}", textColor: "{colors.ink}", rounded: "{rounded.box}", padding: "13px 15px"}
  route-stack: {backgroundColor: "#e5edfc", textColor: "{colors.ink}", rounded: "{rounded.control}", padding: "19px 21px"}
  reading-sheet: {backgroundColor: "{colors.sheet}", rounded: "{rounded.sheet}", padding: "{spacing.sheet-inset}"}
  scenario-position: {textColor: "#665077", typography: "{typography.quiz-position}"}
  practice-choice: {backgroundColor: "{colors.paper}", textColor: "{colors.ink}", rounded: "{rounded.choice}", padding: "10px 12px"}
  practice-choice-correct: {backgroundColor: "#e4f1e6"}
  practice-choice-reconsider: {backgroundColor: "#fbebdc"}
  check-box: {backgroundColor: "{colors.sheet}", rounded: "{rounded.box}", width: "23px", height: "23px"}
  check-box-checked: {backgroundColor: "#376e53", textColor: "{colors.reverse}"}
---

# Design System: Signal 17 校园信号站

## Overview

**Creative North Star: "Campus radio print studio"**

Signal 17 looks like a family guide from the print desk of a campus radio station. The drawing does some of the teaching: behind the megaphone is a school notice with the date picked out in yellow. The reader can see what to check before reading the explanation.

The illustrations carry the halftone dots, hatching and ink flecks. The pages around them are quiet enough to read twice: once in English and once in Simplified Chinese. Both versions sit at the point of use, from the title to the answer after a practice choice.

**Key Characteristics:**
- Cobalt actions on warm paper, with yellow highlights in the artwork.
- A numbered programme cover and a matching illustrated chapter header.
- Paired languages, short reading measures and written explanations of state.

## Colors

**Primary — station cobalt.** `blue` identifies the station, links, the current navigation item, figure numbers and forward actions. `blue-dark` is the primary button hover; `focus` is the keyboard outline. Reversed button text and ticks are white. The poster has its own lighter blue ground, `poster-blue`.

**Secondary — highlighter yellow.** The calendar block in `assets/campaign-poster.svg` uses `date-yellow`; the check seal and the three sound marks use separate inks (`#ffd25a` and `#ffda6c`). The stylesheet declares a yellow reference (`--yellow: #ffcf54`), but no control draws its fill from it.

**Tertiary — chapter papers.** Each chapter sets three local colours: `cover` for the paper, `edge` for the hairline, `shade` for the hover edge and the mixed ink of the number capsule. The same paper and edge return in the chapter header.

| Token prefix | Programme | Drawing |
| --- | --- | --- |
| `why` · straw | 01 Why it matters / 为何重要 | Two speech bubbles and a heart |
| `facts` · powder blue | 02 Know the facts / 了解事实 | A source sheet and a magnifying glass |
| `practice` · lilac | 03 Try it yourself / 亲自试一试 | Two lettered response cards |
| `action` · mint | 04 What you can do / 你可以做什么 | A checked flag |

**Neutrals — page, sheet and rule.** `paper` is the warm page; `sheet` is the slightly lighter stock behind an exercise or menu. `band` runs beneath the chapter shelf. `line` divides reading sections without enclosing every paragraph. `ink` carries titles; `muted` carries supporting labels, captions and parallel Chinese prose. The sidecar's tonal strips are swatch previews, not extra interface colours.

**The Two Inks Rule.** Cobalt leads the interface. Yellow picks out the evidence and broadcast marks inside the artwork.

## Typography

The local files are **Bricolage Grotesque** (`assets/fonts/bricolage.woff2`, CSS family `Bricolage`, weights 200–800) and **Public Sans** (`assets/fonts/public-sans.woff2`, weights 100–900). Both stacks fall back through PingFang SC, Microsoft YaHei and Noto Sans CJK SC for Chinese glyphs. The guide needs no font service. The hierarchy changes by role rather than by a single scale ratio; `display-narrow` is the English headline exception for the smallest phones.

| Role | How it reads |
| --- | --- |
| Display and wordmark | The English campaign line has a deliberate break after “before”, tight tracking and optical size 80. The paired Chinese headline has more leading and a cobalt ink. The station name uses the same heavy display face at 28px, dropping to 24px on compact screens. |
| Reader and chapter headers | Standalone reader titles use `headline`; the four paper headers use `chapter-title` with an ink Chinese line below. Section headings use `subhead`; a reading subheading is 22px. |
| Shelf titles | The shelf heading ranges from 30px to 39px on wide screens. A cover uses `title` with a Public Sans/CJK companion (14px, weight 550) underneath. |
| Reading copy | Page default is 16px with 1.5 leading. English paragraphs open to 1.65; paired reader Chinese uses `body-zh` with a 5px gap after the English. The general measure is 69ch; the wide home introduction is 54ch. |
| Actions and labels | Public Sans keeps navigation and verbs compact. Inline translations usually use `max(12px, .88em)`; figure numbers, folios, scores and transcript times stay legible through weight or tabular numerals rather than a separate mono face. |

Chinese-only mode promotes the Chinese headline to ink (`clamp(45px, 4.7vw, 76px)` on the home page). Reader paragraphs also take ink and 1.8 leading; short paired labels take the full line size. English-only mode removes the Chinese companion. Switching language keeps the current chapter, answers and checklist in place.

**The Reading Pair Rule.** Stack translated paragraphs and chapter titles. Let short navigation and action labels share a wrapping baseline.

## Layout

- **Shared frame.** Masthead, hero, shelf contents, reader and footer share a centred width of `min(1248px, calc(100% - clamp(40px, 9vw, 152px)))`. Paper and the ruled shelf band extend to the edges. The wide masthead is 78px high at minimum; it stays in document flow.
- **Home composition.** A `1fr : 1.04fr` grid holds the message and actions on the left and the complete captioned poster on the right. Its gap ranges from 30px to 83px. Below, four equal covers share a row with a 16px gap. The sources row sits below the covers; it is the fifth reader entry, not a fifth pastel cover.
- **Reader composition.** A sticky contents column (`clamp(197px, 20vw, 255px)`, 20px from the top) sits beside a reading column up to 810px wide. Short back links, chapter headers and a ruled onward row orient the reader. Exercises use the same column, with a fluid inset of 18–34px; ordinary examples use a dividing rule.

| Viewport | Implemented change |
| --- | --- |
| ≥1600px | Hero padding settles at 75px above and 65px below; the frame stays capped. |
| ≤1100px | Hero gap becomes 35px; shelf gaps become 12px. The masthead drops its Chinese brand descriptor. Contents narrows to 195px beside a fluid reader. |
| ≤820px | The shelf becomes two columns; the reader becomes one column up to 720px with no sidebar. The masthead is 68px high at minimum. The home hero still has two columns. |
| ≤660px | The frame has 19px side margins. Brand and language control occupy the first row; the three nav links occupy the second. The Chinese brand descriptor returns. The hero stacks copy, actions, then poster; English display is `clamp(55px, 11.7vw, 76px)` at .95 leading. The two-column shelf keeps 10px gaps. The published calendar entry stacks above its fit-content crop. |
| ≤375px | Side margins narrow to 16px, cover padding to 10px. At a 320px viewport the English headline is 48.8px in a 288px column: `clamp(47px, 15.25vw, 55px)` has a 47px floor. The brand descriptor and cover arrows drop out; folios, artwork and both titles remain. |

The notice-check infographic responds to its **container**, independently of these viewport breakpoints. Above 570px it shows the horizontal 750 × 194 SVG. At an inline size of 570px or less it shows the same three steps as a stacked, bilingual ordered list. The figure number, caption and download remain in both layouts.

In print, the page uses a full-width, white reading surface. The masthead, footer, contents, back/onward navigation, buttons and video controls are omitted; the poster straightens and loses its shadow. Figures, examples and chapter covers request unbroken placement.

## Elevation & Depth

Most pieces are flat sheets. At rest the poster link rotates 1.3° (0.8° on phones), with a fine blue edge and a low shadow (`0 7px 14px -8px #27386885`). It straightens toward 0.25° on hover. The language menu is the other cast shadow (`0 8px 22px #233c491a`); it sits 8px below the trigger. A programme cover rises 3px on hover by translation and a darker border alone.

**The Paper Edge Rule.** Separate reading surfaces with paper tones and a thin rule. Cast a shadow where a print edge or an open menu needs to lift.

## Shapes

The poster is a square-cornered sheet with its entire 660 × 452 composition visible. Registration crosses, cut lines, stipple, the checked seal and the cable are drawn inside the SVG. The screen controls have much smaller silhouettes: 7px corners for buttons, covers, chapter headers and the film frame; 8px for exercise sheets and the popover; 6px for choices. A 15px-radius outlined folio identifies a chapter. Circular answer letters and a small square checkbox distinguish choosing one answer from checking several items. Direction, play, expand and check marks are stroke SVGs, not font glyphs.

## Components

- **Masthead and language picker.** The station mark links home. The current nav destination has cobalt text and a 2px underline (`aria-current`); hover changes the ink. The globe button opens a right-aligned menu for both languages, 简体中文 or English. The selected option has a check and pale blue fill. Opening focuses that option; arrows, Home and End move between options. Selection or Escape returns focus to the trigger; leaving or clicking outside closes the menu. The preference is saved locally when storage is available.
- **Reading actions.** The primary action pairs a verb with an arrow (or a download mark); its minimum height is 48px on wide screens. The film link is an ink label with a cobalt play circle. Paper-filled secondary buttons handle retry, copy and script download (44px minimum); the borderless reset is muted and disabled on an empty checklist. Primary and secondary buttons travel down 1px on press. Keyboard focus uses a 3px cobalt outline, generally offset 4px.
- **Programme cover and figure.** Each whole cover is a link: number at upper left, drawing at upper right, titles anchored below, forward arrow at the lower edge. Its chapter header repeats the paper and drawing at reading scale. Figures carry a blue number and a bilingual caption; the home poster and expand affordance lead to a dedicated reader page with the original SVG to save.
- **Reader navigation and sources.** Hash links open chapters, the poster, film and numbered references within the same static file. A change moves focus to the heading or deep-linked item and updates the current links and page title. Native question and transcript disclosures turn their chevron 180° when open. The film uses a local 16:9 player, on-screen bilingual captions and a time-coded transcript; navigating away pauses playback.
- **Published entry and teaching crop (`#calendar-comparison`).** Two captioned quotations sit in a `1.15fr 1fr` grid with a 14px gap. “Published entry / 原文摘录” shows the NYC Public Schools winter recess dates (Dec 24, 2026–Jan 1, 2027) above a rule and the event wording below. “Teaching crop / 教学裁剪示例” keeps the wording but drops both dates. The source has a solid edge and pale blue stock; the bottom-aligned crop has a dashed edge and sheet stock. “See what’s missing” is a native disclosure, followed by a link to the publisher. Both excerpts and the explanation work offline.
- **Notice check (`#infographic`).** The narrow list spells out “Find the original”, “Check the date” and “Share the link”, each with Chinese directly below. A source sheet, clock and link arrow in cobalt (22px) sit on a dotted vertical route. Rows have a 15px gap on a blue sheet; the download always gives the original horizontal SVG.
- **Practice notice.** Three made-up notices show one at a time. A small, nonwrapping `1 / 3` position sits alongside the bilingual heading on its baseline (14px, weight 650, tabular figures); “Scenario / 情境” is screen-reader text. Selecting once locks the lettered choices. The evidence-backed choice goes green; a different chosen answer goes warm peach. Focus moves to the explanation for that choice, with a written “Best response” letter and a next action. The takeaway counts first choices; retry clears the responses. Without JavaScript, the alternatives and their answers are readable in the page.
- **Before I forward.** Four native checkboxes sit in ruled bilingual rows. A checked box fills green and gains a white tick. A 7px progress bar and live `n / 4` count update together; all four checks reveal the ready-to-share message. The state is kept locally when possible. Reset clears it and focuses the first box. Copying the family plan uses the visible language(s) and reports success or leaves the text selected for manual copying.
- **Motion.** Control feedback uses the shared `cubic-bezier(.2,.72,.22,1)`: 150ms for buttons, 160ms for covers, nav rules and disclosure chevrons, 230ms for the poster. Pages and the language menu appear from .85 to full opacity in 140ms with `ease-out`. Reduced-motion mode removes animations and transitions; focus and feedback still change immediately.

## Do's and Don'ts

### Do
- Do repeat the chapter’s paper, drawing and title when the reader opens it.
- Do keep the poster, fonts, film and reading interactions available when the file opens offline.
- Do name the best response and explain why it matches the original notice.

### Don't
- Don't put the poster’s texture or tilt on a page of reading copy.
- Don't leave Chinese in a supporting caption style when it is the selected reading language.
- Don't make colour the only way to recognise a current page, a checked item or a practice answer.
