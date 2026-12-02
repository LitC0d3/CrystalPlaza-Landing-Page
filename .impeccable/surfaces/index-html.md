---
version: 1
slug: "index-html"
primary_target: "index.html"
related_targets: ["venue.html","contact.html"]
---

## Scope

Whole public site of Crystal Plaza (index, venue + six room pages, services, gallery, vendors, journal + posts, contact). Visitor mode: Persuade (the contact page's form is the working action).

## Audience, job, action

Couples and families (mostly weddings; kosher, South Asian, Bar/Bat Mitzvah, galas, corporate) judging fit on a phone, then requesting a tour/inquiry. Proof: real photography of every room, exact room facts, in-house kosher kitchen, real preferred vendor list. Constraints: keep all current sections/content/functions, keep the existing logo, English copy, no invented claims.

## Direction contract

THESIS: Crystal Plaza published as the wedding issue of a fashion magazine: the house's rooms are the features, its couples are the cover. Refuses the category default of a centred headline over a slideshow followed by a grid of equal room cards.

OWN-WORLD: Gallery-white coated stock (#F6F5F2) and ink black (#0D0D0D) as whole fields, never accents; full-colour photography at full-page scale (client revision 2026-12-02: no black and white, the colour is the proof); high-contrast Didone display (Bodoni Moda, self-hosted) against a clean geometric sans for cover lines, captions and controls; gilt (#B08A4A) only on folios and the issue line. Pages behave like spreads: full-bleed plates, cover lines, a numbered contents page, captions seamed to every photo, a page folio. Raises carried: spec tally (from Cloud Quarry): every room states sq ft, guests and level in one fixed block; seamed captions (from Memory Quilt): every photo names its room or occasion; fixed slots (from Seven-Segment): the tally sits in the same position on every room page; numbered exits (from ANSI Nightboard): the contents numbers the rooms and each feature ends on "Next: No. 0X".

STORY: The visitor sees a real Crystal Plaza wedding as a cover, reads the rooms as cover lines with their real numbers, turns to the contents page and sees the whole house in order, believes it can host every part of their day (including kosher and South Asian catering), and checks their date.

FIRST VIEWPORT: Desktop: left ~60% a full-height colour plate (the Grand Ballroom dressed for a reception; logo falls on the gold ceiling), the CRYSTAL PLAZA logo as masthead across the top at full width in white over the image; right column of four Didone cover lines with sans specs beneath (Ballroom, Gardens, Kosher kitchen, Penthouse); issue line "Livingston, NJ · The Wedding Issue" top right; a black inquiry strip across the bottom with three working selects (event type, guests, month) and a "Check your date" button that carries the choices into the contact form. Mobile: the plate fills the screen with the masthead on top, one cover line over the image, the strip sits below as the first thing after the cover.

FORM: Bridal fashion magazine issue, position 4 of 7 on the ordered list. seed:797b4a14e41f739b. Signature interaction: the "turn the page" contents: hovering/focusing a numbered room on the contents spread swaps the large plate beside it (with a clip-path wipe), and every room page ends with a "Next: No. 0X" spread link. Motion grammar: plates reveal with a vertical clip-path wipe once, ease-out, from a visible default; nothing else animates.

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance

## Unresolved

- Inquiry form submission endpoint (Squarespace today; static site needs Formspree/own service). Built to accept an action URL; until set, submissions open a prefilled email to events@crystalplaza.com.
