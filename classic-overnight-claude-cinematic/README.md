# Classic Jewellery overnight showcase: Claude, direction A, Cinematic Bench Film (20 Dec 2026)

**Where it lives:** a private Claude artifact, "Classic Jewellery cinematic showcase" (https://claude.ai/artifact/XCCHEo2SCdhWZNh69Qt8ra), open in David's Claude chat tab. The code is in this folder. Classic's photos are NOT here: the repo is public and they belong to the business.

## What it is, top to bottom
1. **Bench film hero** [the opening scene]:
   - full-bleed photo of Amer at his bench [edge to edge], with a film grade and animated grain
   - a slow push-in on load [the image eases closer]
   - an oversized kinetic headline, "The Burlington / Goldsmith", using a line-mask reveal [huge words slide up into view]
   - the subline "Jewellery, made personal."
2. **Ring vitrine** [the display-case scene]:
   - the real aqua halo, cut out, in a dark stage with a drop shadow
   - a specular sweep masked to the ring's own shape [a gleam crosses the metal]
   - a giant ghost word, "Made personal.", drifting behind it on scroll
3. **Cinematic cuts:** five real pieces, one per full-screen scene (solitaire, bypass, three stones, halo, signet). Scale-in reveals and letter-by-letter kinetic titles. Scenes alternate sides.
4. **Craft** (light editorial paper):
   - big typographic service rows
   - hover-reveal [a piece appears beside the cursor] with four more real pieces, on desktop only
5. **Specials index:** Omega $7,500.00, Tudor $2,600.00, heart pendant $12,500.00, as listed on the site, with availability and currency to confirm. Then the Readers' Choice years lighting up, also to confirm.
6. **Visit:** address, a magnetic call pill, a maps link. Hours are to confirm.

Plus a demo label (fixed pill and footer) and credits.

## Picture-use audit (cap: 2; target: 1)
| Picture (Classic source file) | Where | Count |
|---|---|---|
| Bench, Amer (8986800) | hero film | 1 |
| Aqua halo (20200306-165247) | vitrine | 1 |
| Solitaire (picture-011) | scene one | 1 |
| Pink bypass (2888038) | scene two | 1 |
| Three-stone band (4733916) | scene three | 1 |
| Red halo (4104340) | scene four | 1 |
| Rose gold signet (3756827) | scene five | 1 |
| Green oval halo (20190430-180256) | craft reveal | 1 |
| Blue-green cushion (picture-021b) | craft reveal | 1 |
| Green emerald-cut, gold (dscn2598) | craft reveal | 1 |
| Filigree band (20190507-144348-0) | craft reveal | 1 |

That's 11 pictures, each used once. The aqua image is also used as the CSS mask for its own gleam: same picture, same place, not shown twice. No fake 3D and no generated imagery. Photos are cut out with the isnet-general-use matting model, defringed and upscaled with Lanczos and unsharp, labelled "enhanced".

## Cursor glow (David's favourite)
- **Two layers:**
  - a 72vmax tan halo, rgba(200,174,121), lerp 0.07 [follows smoothly with a lag]
  - a 22vmax brighter core, lerp 0.18
  - blend mode "screen" on dark sections, switching to "multiply" on the light craft section so it still reads
- **Phones** (coarse pointer): an ambient drift on a slow Lissajous path [the glow wanders gently by itself]. It jumps to a finger while touching, then drifts again after 2.5 s.
- **Reduced motion:** the glow is stationary at 60%/40% of the screen. All animation is off; headline and images show in their final state. Nothing moves.

## Verified this pass
- **Tan = #C8AE79**, sampled from classicjewellery.ca's own CSS: rgb(200,174,121), used 46 times. This settles the v7 tan clash. GPT's value was right.
- **Logo:** live text in a hosted script font named "Chopin", licence unknown. The site's declared fallback is "Cookie" (SIL OFL). The showcase uses Cookie, so it's close to the logo but not identical (STOP: real logo file).
- **Site text font:** Montserrat.

## Checks run
- **Laptop** 1200x800: hero, scene, craft, specials and visit. Fixed: the headline covering Amer's face; abrupt section joins.
- **Phone** 390x844, nine positions. Fixed: header legibility with a feathered backdrop that flips to ink over light sections; demo label shortened on phone.
- **Reduced motion:** fixed the headline staying hidden.
- No page errors. Web fonts can't load in the checker, so the fallback serif was seen.

## Research and licences (pattern only)
- **2026 trend sources:** Figma web design trends 2026 (oversized, motion type as storytelling); Lovable 2026 (kinetic type in hero sections, not body copy); Clutch 2026 (trailing cursor effects, scroll-triggered reveals); dev.to 2026 (cursor-reactive scroll parallax).
- **Earlier references:** ORE (Awwwards SOTD), Cartier Watches and Wonders 2026, Swiper jewellery template (single-light black).
- **Lenis 1.3.17:** MIT, darkroom.engineering, published 28 Dec 2025. Shipped locally with its LICENSE, because jsdelivr is blocked from this session.
- **GSAP:** not used here, to keep the phone load light. Its Standard No Charge licence was checked earlier.
- **Fonts:** Instrument Serif, Inter Tight, Cookie (SIL OFL, Google Fonts).
- **Matting:** rembg MIT; the isnet model licence still to re-verify.
- **Everything else:** code written for this showcase.

## STOPs for David
- Photo permission from Amer.
- A sharper bench photo (the source is 314x235).
- The real logo file.
- Stone and metal identities.
- Specials, award years and hours.

## Upgraded vocabulary
| David's words | Upgraded phrase | Plain meaning |
|---|---|---|
| "glow following the mouse" | "lerped dual-layer cursor glow with blend-mode switching" | a soft tan light trails your pointer and stays visible on light and dark |
| "on phone too" | "ambient touch equivalent: autonomous drift path plus touch-follow" | on a phone the glow wanders by itself and follows your finger |
| "nothing moves if reduce motion" | "stationary reduced-motion state with final-frame rendering" | everything shows in place, still |
| "big moving words" | "oversized kinetic typography with line-mask reveal" | huge headline words slide up into view |
| "cinematic bench" | "full-bleed film-graded hero with grain and push-in" | the bench photo fills the screen like a film shot |
| "ring shine" | "specular sweep masked to the product alpha" | a gleam crosses only the ring's metal |
| "picture max twice" | "asset-usage cap; one primary use per image" | every photo appears once |
| "no sharp boxes" | "tonal section joins and feathered backdrops" | sections melt into each other |
