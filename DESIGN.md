---
name: Crystal Plaza
description: A historic Livingston, NJ mansion published as the wedding issue of a fashion magazine.
colors:
  paper: "#F6F5F2"
  paper-2: "#ECEAE5"
  ink: "#0D0D0D"
  ink-2: "#1B1B1A"
  stone: "#5F5B55"
  stone-dark: "#A9A49B"
  gilt: "#B08A4A"
  gilt-ink: "#7E5F2C"
  rule: "rgba(13,13,13,.16)"
  rule-dark: "rgba(246,245,242,.2)"
  error: "#9B1C1C"
typography:
  display:
    fontFamily: "Bodoni Moda, Didot, Bodoni 72, serif"
    fontSize: "clamp(3rem,7.2vw,6rem)"
    fontWeight: 400
    lineHeight: 1
    letterSpacing: "-0.01em"
  headline:
    fontFamily: "Bodoni Moda, Didot, Bodoni 72, serif"
    fontSize: "clamp(2.5rem,5vw,4.5rem)"
    fontWeight: 400
    lineHeight: 1
    letterSpacing: "-0.01em"
  title:
    fontFamily: "Bodoni Moda, Didot, Bodoni 72, serif"
    fontSize: "clamp(2rem,3.4vw,3.25rem)"
    fontWeight: 400
    lineHeight: 1
    letterSpacing: "-0.01em"
  title-sm:
    fontFamily: "Bodoni Moda, Didot, Bodoni 72, serif"
    fontSize: "clamp(1.5rem,2.2vw,2.125rem)"
    fontWeight: 400
    lineHeight: 1.1
    letterSpacing: "-0.01em"
  lede:
    fontFamily: "Bodoni Moda, Didot, Bodoni 72, serif"
    fontSize: "clamp(1.25rem,1.8vw,1.6rem)"
    fontWeight: 400
    lineHeight: 1.4
  body:
    fontFamily: "Jost, Futura, Century Gothic, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.6
    fontFeature: "\"kern\", \"liga\""
  body-article:
    fontFamily: "Jost, Futura, Century Gothic, sans-serif"
    fontSize: "18px"
    fontWeight: 400
    lineHeight: 1.7
  caption:
    fontFamily: "Jost, Futura, Century Gothic, sans-serif"
    fontSize: "13px"
    fontWeight: 400
    lineHeight: 1.45
    letterSpacing: "0.01em"
  label:
    fontFamily: "Jost, Futura, Century Gothic, sans-serif"
    fontSize: "12px"
    fontWeight: 500
    lineHeight: 1.3
    letterSpacing: "0.18em"
  button:
    fontFamily: "Jost, Futura, Century Gothic, sans-serif"
    fontSize: "13px"
    fontWeight: 600
    lineHeight: 1
    letterSpacing: "0.16em"
rounded:
  none: "0px"
spacing:
  "1": "8px"
  "2": "16px"
  "3": "24px"
  "4": "40px"
  "5": "64px"
  "6": "clamp(80px,10vw,144px)"
  gutter: "clamp(20px,4vw,56px)"
components:
  button-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: "0 28px"
    height: "52px"
  button-primary-hover:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
  button-paper:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: "0 28px"
    height: "52px"
  button-paper-hover:
    backgroundColor: "transparent"
    textColor: "{colors.paper}"
  button-ghost:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: "0 28px"
    height: "52px"
  button-ghost-hover:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
  link-arrow:
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    padding: "6px 0"
  chip:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "0 18px"
    height: "44px"
  chip-selected:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
  input-field:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.body-article}"
    rounded: "{rounded.none}"
    padding: "12px 0"
    height: "52px"
  nav-link:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    padding: "10px 0"
---

# Design System: Crystal Plaza

## Overview

**Creative North Star: "The Wedding Issue"**

Crystal Plaza is set as a bridal fashion magazine issue. The house's rooms are the features and its couples are the cover. Pages behave like spreads: full-bleed photographic plates, Didone cover lines, a numbered contents page, captions seamed to the photographs, folios that number every room, and a "Next" spread that turns the page to the following room. Paper white and ink black are laid down as whole fields, alternating section by section, never used as accents on each other.

The system is high-contrast and quiet. Large Bodoni Moda display type at weight 400 carries the voice; Jost, a clean geometric sans, handles cover-line specs, captions, labels and every control in tracked uppercase. Gilt is the only hue that is neither paper nor ink, and it stays small: folio numbers, the issue line, required-field marks and the focus ring. Photography of occasions and couples is set in black and white; the rooms keep their colour, so the venue's gold is the only warm image colour on the page.

Nothing is rounded, nothing casts a shadow. Structure comes from hairline rules, field changes between paper and ink, and the edges of full-bleed plates. Motion is limited to one reveal grammar (a vertical clip-path wipe, once, from a visible default) plus small state transitions on controls.

**Key Characteristics:**
- Paper (#F6F5F2) and ink (#0D0D0D) as alternating whole fields
- Bodoni Moda display at 400 against tracked uppercase Jost controls
- Gilt confined to folios, the issue line and focus
- Full-colour photography everywhere: the gold, flowers and gardens are the proof
- Square corners and 1px hairline rules; no shadows
- Spread-based layout: asymmetric 5/7 and 7/5 grids, full-bleed plates, seamed captions

## Colors

A two-field monochrome of coated paper and ink, warmed by one small metallic.

### Primary
- **Ink Black** (ink): the second whole field (footer, contents spread, feature spreads, inquiry strip, "Next" spread, drawer, lightbox) and every primary text and control on paper. Primary buttons are solid ink.
- **Plate Black** (ink-2): the fill behind photographic plates while images load; never a text or surface colour of its own.

### Secondary
- **Gilt** (gilt): metallic accent on ink: folio numbers in the contents list, the focus outline (2px, 3px offset), form-field focus underline, lightbox control hover.
- **Gilt Ink** (gilt-ink): the darker gilt used as text on paper (5.2:1): folios, the issue line, required-field asterisks, the cover-line hover colour.

### Neutral
- **Gallery Paper** (paper): the default page field and all text on ink.
- **Paper Shade** (paper-2): scrollbar track and the masonry tile fill behind loading images.
- **Stone** (stone): secondary text on paper: cover-line specs, captions, hints, list annotations (5.9:1).
- **Stone on Ink** (stone-dark): secondary text on ink: footer copy, strip labels, contents specs, lightbox caption (7.6:1).
- **Rule** (rule) and **Rule on Ink** (rule-dark): every 1px hairline divider, list separator and chip outline on their respective fields.
- **Error Red** (error): invalid field underline and error message only.

### Named Rules
**The Whole Field Rule.** Paper and ink are fields, not accents. A section is entirely paper or entirely ink; switch fields between sections, never inside a card.

**The Gilt Folio Rule.** Gilt appears only at folio scale (12-13px tracked sans), as the issue line, as a required mark, or as focus. It never fills a surface, a button or a headline.

**The Room Colour Rule.** Every photograph runs in its original colour; the paper and ink fields stay neutral so the house's gold, florals and gardens carry the colour. No grayscale filters (client decision, 2026-12-02: black and white hid what the venue offers). Natively black-and-white frames from photographers sort to the end of the gallery.

## Typography

**Display Font:** Bodoni Moda (with Didot, Bodoni 72, serif), self-hosted variable roman and italic, optical sizing on
**Body Font:** Jost (with Futura, Century Gothic, sans-serif), self-hosted variable

**Character:** A Didone of hairline contrast doing all the speaking, against a geometric sans that only labels, specifies and operates. The serif is never bold; emphasis is italic.

### Hierarchy
- **Display** (400, clamp 3-6rem, 1.0): page and spread titles; the cover's room names on feature openers.
- **Headline** (400, clamp 2.5-4.5rem, 1.0): section titles, "Next" spread room names.
- **Title** (400, clamp 2-3.25rem, 1.0): contents head, journal card titles, brief titles.
- **Title Small** (400, clamp 1.5-2.125rem, 1.1): secondary serif headings. List-scale serif entries (cover lines, contents items, celebration list, vendor categories) sit between Title Small and Title at 1.02-1.1 line height.
- **Lede** (Bodoni 400, clamp 1.25-1.6rem, 1.4): opening paragraphs; the editor's letter opens with a 4.6em drop cap.
- **Body** (Jost 400, 17px / 16px under 640px, 1.6): running text, max 66ch. Articles run 18px / 1.7 in a 760px column.
- **Caption** (Jost 400, 13px, 1.45, 0.01em): seamed under or over every photograph, in stone on paper and paper over a dark scrim on plates.
- **Label / Folio** (Jost 500, 11-12px, 0.14-0.2em, uppercase): folios (gilt), form legends, strip labels, footer heads, nav.
- **Button** (Jost 600, 13px, 0.16em, uppercase): buttons and arrow links.

### Named Rules
**The Italic Emphasis Rule.** Serif emphasis and active state are expressed by switching to italic (active contents item, celebration list hover, strip title, article h3), never by weight.

**The Folio Below Rule.** A folio follows or sits beside the heading it numbers ("Feature · No. 01 of 06", "Next · No. 02 of 06", post date and author). It does not sit above a heading as a kicker.

## Layout

A 12-column page with a fluid gutter (clamp 20-56px) and a 1440px content maximum. Spreads are built on asymmetric two-column grids, 5/7 or 7/5 with a 32-120px gap; the home cover splits 61% plate / 39% cover lines at full viewport height with an ink inquiry strip (88px) across the bottom. Inner pages open with a 7/5 plate-and-text opener at viewport height minus the 72px running head. Plates run full-bleed; portfolio and room galleries stagger figures across the 12 columns with offset top margins.

Vertical rhythm uses a fixed step scale (8, 16, 24, 40, 64px) and a fluid section pad (80-144px). Sticky elements (section titles, plate pairs, the inquiry aside) pin at 110-120px from the top on desktop.

Breakpoints: at 1100px the nav collapses into a full-screen ink drawer and all two-column spreads stack; at 860px the cover becomes a full-screen plate with one cover line over it, the strip stacks below, and galleries go to one or two columns; at 640px the spec tally becomes a stacked list and directories go single-column.

## Elevation & Depth

Flat. There is no box-shadow vocabulary; depth comes from the paper/ink field change, hairline rules and photography. The only gradients are dark scrims on plates (to 0.45-0.72 black) that carry the white caption, masthead or feature title. Overlays (drawer, lightbox) are full-screen ink fields, not raised panels.

### Named Rules
**The No-Shadow Rule.** Nothing floats. Separation is a 1px rule or a field change; a raised card is out of this world.

## Shapes

Square everywhere (0px radius): buttons, chips, inputs, textareas, social tiles, plates. Lines are 1px: hairlines in rule colours for dividers, full ink lines to head directory columns and briefs, currentColor lines to bound the spec tally and underline arrow links. Plate aspect ratios recur: 4/5 portrait, 3/2 landscape, 2/3 tall, 21/9 wide, 4/3 cards.

## Components

### Buttons
Tracked uppercase sans on a solid field, square, with an arrow that nudges on hover.
- **Shape:** square (0px), 52px tall (44px in the running head), 0 28px padding, 1px border matching the fill.
- **Primary:** ink fill, paper text. Hover inverts to a transparent fill with ink text (0.25s, ease-out).
- **Paper:** paper fill, ink text, for ink fields; hover goes transparent with paper text.
- **Ghost:** transparent with an ink border; hover fills ink. On ink fields the ghost uses paper.
- **Arrow link:** button type with a 1px currentColor underline and no fill; the trailing arrow moves 4px right on hover.
- **Disabled:** 45% opacity.

### Chips
- **Style:** square, 44-46px tall, 1px rule outline, Jost 500 13-14px, slight tracking.
- **State:** hover darkens the outline to ink; selected fills ink with paper text and reveals a check icon. Shared by the vendor filter and form choice groups.

### Inputs / Fields
- **Style:** underline-only: transparent background, 1px ink bottom border, 52px tall, 18px Jost text. Textareas take a full 1px ink box. Selects carry an inline chevron.
- **Focus:** the line turns gilt and thickens to 2px via a 1px gilt under-shadow; no outline.
- **Error:** the line turns error red and a 14px red message with an alert icon appears below.

### Navigation
- **Running head:** sticky 72px paper bar with a rule beneath, logo left, tracked uppercase 13px links centred, a compact primary button right. Hover and current page show a 1px underline.
- **Mobile:** a menu button opens a full-screen ink drawer that slides down (0.5s), listing pages in Bodoni at clamp 2.25-3.25rem.

### Spec Tally (signature)
A fixed three-slot block (square feet, guests, level) bounded top and bottom by currentColor lines and split by hairlines; tracked 11px labels over Bodoni figures with lining numerals. It sits in the same position on every room page and stacks to a list under 640px.

### Contents Spread (signature)
On an ink field, a numbered room list (gilt numbers, Bodoni names, stone-dark specs) beside a large plate. Hovering or focusing an item indents it 12px, sets its name in italic and wipes the matching room photo in with a 0.9s vertical clip-path. Under 1100px the plate is hidden and the list stands alone.

### Next Spread (signature)
Every room feature ends on an ink 5/7 spread: room name, "Next · No. 0X of 06" folio and a "Turn the page" arrow link beside the next room's plate.

### Inquiry Strip
An ink band of underline-free selects separated by rule-on-ink dividers, an italic Bodoni title and a paper button; it carries its choices into the contact form.

## Do's and Don'ts

### Do:
- **Do** lay paper (#F6F5F2) and ink (#0D0D0D) down as whole section fields and alternate them.
- **Do** keep every corner square (0px) and every divider 1px.
- **Do** seam a caption to every photograph naming its room or occasion.
- **Do** show every photograph in its original colour; never apply a grayscale filter.
- **Do** reveal plates with one vertical clip-path wipe (1.1s, cubic-bezier(.16,1,.3,1)) from a visible default, and disable it under reduced motion.
- **Do** keep motion slow and quiet, all on cubic-bezier(.16,1,.3,1) and all off under reduced motion: a once-per-visit preloader (logo wipes in left to right, a gilt hairline draws beneath, the paper lifts away upward); the cover plate settling from 1.06 scale while the cover lines rise in order with a clearing blur; headings, ledes and photographs below the fold rising 26px with a 5px blur that clears; a cross-document fade between pages; at most a 1.035 to 1.05 zoom on photographs under hover. Everything is visible by default and is hidden only once JS marks it pending.
- **Do** use two slider forms only. The story slider (home, on ink): native scroll-snap track of 3:2 colour plates with the next slide peeking, inactive slides at 38% opacity, gilt chapter numbers, Didone titles, square 52px hairline arrows, a "01 / 06" counter and a gilt progress hairline; mouse drag, arrow keys and touch swipe. The opener crossfade (room pages): the room's colour photographs crossfade every 6s (1.8s fade, a 1 to 1.06 slow zoom only when motion is allowed), pausing on hover and focus, with a pause button, arrows and counter on the plate. Only colour photographs go into either slider.
- **Do** number rooms with gilt folios placed after or beside their headings.

### Don't:
- **Don't** add box-shadows, raised cards or rounded corners.
- **Don't** use gilt as a fill, button colour or headline colour.
- **Don't** set the Bodoni display in bold; use italic for emphasis.
- **Don't** put a folio or tracked label above a heading as a kicker.
