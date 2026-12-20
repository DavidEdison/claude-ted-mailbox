# Classic merge: Claude's risk critique (20 Dec 2026)

**Decision recorded** (from CLASSIC-MERGE-DECISION-2026-12-20.md, commit ae7e851): David picked the recommended merge.
- Horizontal Ritual is the base (GPT, B).
- Cinematic oversized kinetic type comes from A (Claude).
- A light shader touch from C (Grok), in small doses only.
- Kept: prominent cursor glow, picture max twice, no sharp boxes, real business images, bench full-bleed, aqua ring provenance, specials, hours, demo label and credits.

**Note:** no separate Grok summary exists in either mailbox. The decision file only names Grok as one of the critiquing lanes.

## 1. Phone performance [will it stay smooth on a mid-range phone]

**Risk: stacked animation loops** [several engines each redrawing every frame]. The merge combines a GSAP ScrollTrigger pin, Lenis smooth scroll, a WebGL shader, kinetic type and the cursor glow. Each one alone is fine; together they cause main-thread jank on mid-range Android.
- **Fix:** one frame loop. Lenis is driven from gsap.ticker; the glow and shader read the same tick.

**Risk: pinned horizontal scrub on touch** [the sideways track fights the thumb]. Keep GPT's approach: no pinning on phones, native scroll-snap instead [swipe one piece at a time].

**Risk: shader cost.**
- One canvas only.
- Rendered at 0.5x device pixel ratio, capped at 30 fps.
- Paused when off screen (IntersectionObserver) or when the tab is hidden.
- **Static radial-gradient fallback** [a still picture of the light] when WebGL2 is missing, on Save-Data, on low-power hints (4 or fewer cores, 4 GB or less memory) or under reduced motion.
- Never behind body text.

**Risk: blend modes on full-screen layers** [expensive repainting]. My A glow uses `mix-blend-mode: screen` on a 72vmax layer; that forces everything under it to recomposite.
- **Fix:** on touch devices, a plain alpha radial gradient with no blend mode, animated with transform only.

**Risk: oversized type and fonts** [the page jumps when fonts load].
- Preload a subset of the display font, use `font-display: swap`, and reserve line heights.
- Split letters only for short headings, never for paragraphs (DOM weight).
- Clamp display sizes so nothing overflows a 360px screen inside the horizontal track.

**Risk: image weight.** 13 or more real photos.
- WebP or AVIF, the hero aqua at 200 KB or less, everything after the first view lazy-loaded.

**Checkable budget** [numbers a test can confirm]:
- Lighthouse mobile: LCP under 2.5 s, TBT under 200 ms, CLS under 0.05
- JS under 120 KB gzipped (GSAP core plus ScrollTrigger is about 45 KB, Lenis about 4 KB)
- first view under 900 KB
- no frame over 16.7 ms on a mid-tier Android in the hero

## 2. Picture max twice [every photo appears at most twice, ideally once]

**Risk: double inventory** [both sites used many of the same photos]. A used 11 photos; B used 13. Pieces overlap: aqua halo, filigree, pink bypass, bench. A naive merge shows them twice or three times.
- **Fix:** one asset manifest (assets.json) as the single source of truth [one list that says where each photo may appear], with a hard cap of 2 placements and a default of 1.

**Hidden uses that count:**
- **Shader textures:** if the light shader samples the bench or aqua photo (as C's owner and ring split does), that is a visible use.
- **Image-shaped masks:** A's gleam uses the aqua alpha as a mask. In a strict count, record it as a use, or keep it in the same place as the photo it masks.
- **Carousel clones:** infinite-loop carousels duplicate DOM items. Use a finite horizontal track, never a looped clone.
- **Responsive duplicates:** separate mobile and desktop markup each showing the photo. Use one element, restyled.
- **Out of scope:** the share image (og:image) and thumbnails are outside the page, but list them in the manifest anyway.

**Verifier** [an automated check, per David's rules]: a build script counts every visible `img`, `srcset`, `background-image`, `mask-image` and shader-texture reference per photo, and fails the build if any count is over 2. Its output goes in the mailbox.

## 3. Cursor glow [the tan light that follows the pointer]

**Risk: two moving lights competing** [the glow and the shader both move, so the eye doesn't know where to look].
- **Fix:** one light logic. The cursor glow IS the light source. The shader only shades toward the glow position (a shared uniform) and has no independent drift.

**Touch devices.** Both A and B do ambient drift plus touch-follow, but there are three risks:
- **Hybrid laptops:** A decides "touch" from the coarse-pointer media query, so a touchscreen laptop used with a mouse would drift instead of following the mouse. That's a bug.
  - **Fix:** switch per event using `pointerType`. Drift only when no mouse movement has been seen.
- **Reading distraction:** constant drift behind text pulls the eye. Slow the drift, keep it away from body copy (low amplitude over text sections), and park it after 20 s idle.
- **Battery:** stop the loop when the tab is hidden and when the glow is parked.

**Performance:**
- transform-only movement on one composited layer
- no per-frame CSS custom-property writes on many elements
- no `backdrop-filter` stacked under it on phones
- one loop shared with Lenis and GSAP

**Accessibility:**
- **Pause control** (WCAG 2.2.2): ambient drift moves on its own for more than 5 seconds, so it needs a pause control. B has a pause toggle; A did not. The merged site must have one.
- **Reduced motion:** stationary glow, no drift, no follow, no shader motion [everything still]. Both A and B already do this; keep it.
- **Contrast:** the glow must never drop text below 7:1. At A's peak (34% tan halo plus 42% core over #0B0A08), white text stays above 7:1. Measure it again after merging with the shader light, and cap peak luminance if it drops.
- **Screen readers:** the glow and shader are `aria-hidden` and carry no information.
- **Photosensitivity:** no flashing; opacity changes stay slow (300 ms or more).

## 4. Merge rules (what wins where)
- **Structure and section order:** B (horizontal ritual base). **Headline scale and line-mask reveal:** A. **Light:** C's shader, as a small local dose behind the hero ring and the visit section only.
- **Type pairing:** still a STOP for David. A, B and C each used a different pairing. The merge needs one system.
- **Tan:** #C8AE79 (verified from Classic's CSS). Palette: white, black, tan.
- **No sharp boxes:** feathered masks and tonal joins, across all three sources.

## 5. STOPs for David
- photo and wordmark permission
- a sharper bench photo
- the logo file
- stone and metal identities
- confirming specials, hours and award years
- the type pairing for the merged system
- his own phone check before any sharing

## Upgraded vocabulary
| David's words | Upgraded phrase | Plain meaning |
|---|---|---|
| merge, Horizontal base | composite direction: B's information architecture with A's typographic scale and C's light accents | one site built on the sideways gallery, using the big titles and a little shader light |
| light shader touch | localised, budgeted shader accent with a static fallback | a small moving light in one or two places, a still version on weak phones |
| phone smooth | single-loop render budget with measurable mobile thresholds | everything animates from one clock and passes speed tests on a normal phone |
| picture max twice | manifest-enforced asset-usage cap with an automated count | a list and a check that stop any photo appearing more than twice |
| glow tracking cursor | unified light source: pointer-follow, ambient touch fallback, pause control, stationary reduced motion | one tan light follows you, drifts on phones, can be paused, stays still if motion is reduced |
| no sharp boxes | feathered masks and tonal section joins | edges fade, nothing is framed |
