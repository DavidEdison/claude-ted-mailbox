# Classic Jewellery v7: one cohesive system (Claude lane: references, design system, hero realism)

**Status:** plan only, no site code yet. A hero proof was made privately (it uses Classic's photos, so it isn't in this public repo).

## 1. Diagnosis: why v5 and v6 failed
- **Hero object had no photorealism and no provenance** [the ring looked fake because it was made up, not photographed]. A reconstruction can't beat a real photo of a real piece, so it is retired.
- **The visual system was incoherent** [every section looked like a different site]: mixed fonts, oval crops next to full photos, several greys.
- **Integration was wrong** [pictures sat on the page like stickers]: oval masks and boxes instead of the photo living in the scene.

## 2. Reel law applied
The reel audit files were not found in claude-ted-mailbox, gpt-ted-mailbox or motion-websites. These are the lessons held in chat:
- **Product ritual hero:** the real object, lit, moving on load. Classic's ritual is Amer at the bench and the ring in light.
- **Show the making:** before, during and after.
- **Name every effect.**
- **Rhythm:** GSAP plus Lenis.
- **Build, screenshot, fix.**
- **Licence-check, then rebuild in our own code.**

## 3. References (pattern only, nothing copied)
- **ORE Bespoke (Awwwards Site of the Day, Jul 2022):** section-based scroll, interactive product slider, draggable projects, variable font.
- **Cartier Watches & Wonders 2026 (Site of the Day, May 25 2026)** and **Tamannaah Fine Jewellery (Site of the Day, Jun 8 2026):** current luxury bar.
- **Krishaweb 2026 lessons:** lifestyle or atmosphere photography beats product-on-white; luxury sites should slow the visitor down.
- **Swiper Studio jewellery template:** single-light product photography on black velvet. This validates a dark vitrine for metal and stones.
- **Celestia Luxe (Framer):** restrained motion, photos fade up from dark.
- **Framer jewellery templates (Aureum Atelier and others):** studied for pattern only. Framer templates are for Framer sites, so nothing is reused.

## 4. Design system (one system, every section)
- **Colour tokens:**
  - vitrine #0E0C08 [near-black stage]
  - stage #1E1A12 [warm tan-black]
  - tan #C9B48A, an ESTIMATE: sample the real hex from Classic's logo before the build
  - paper #FFFFFF
  - ink #0B0B0B
  - marble #D7D8DB [measured from Classic's own photo grounds]
- **Zoning:** dark vitrine only for the ring hero and the bench film. Light editorial paper and marble for the trust sections: pieces, services, awards, visit.
- **Type: best of 3, pick Instrument Serif with Inter Tight** (both SIL OFL).
  - A, picked: Instrument Serif display plus Inter Tight UI. It's a lighter, current editorial look.
  - B: Bodoni Moda plus Manrope (v6), too formal.
  - C: Italiana caps plus Jost, too thin on phones.
  - This is a taste STOP: David picks from three type specimens before the build.
  - Scale is 1.333: 14, 16, 18, 24, 32, 43, 57, 76, 101, 134px. Display line height 1.0 with -1% tracking. Body 1.6.
- **Spacing:** 8px base. Section rhythm is 160px on desktop and 96px on phone. 12-column grid, 1240px max width, 24px gutters.
- **Shape:** pills (999px radius) for controls. No rules, boxes or frames. Photos either fill the screen or are cut out. No ovals.
- **Motion:**
  - one easing curve, expo-out cubic-bezier(.2,.7,.1,1)
  - three durations: 0.6, 0.9 and 1.2s
  - Lenis smooth scroll at lerp 0.1; GSAP ScrollTrigger scrub for pinned scenes
  - the first second always moves
  - Reduce Motion slows things down but never freezes them, and there is a pause control

## 5. Hero object realism (the non-negotiable)
- **Best of 3 real published rings:**
  - **Picked: the blue emerald-cut halo** (20200306-165247, 863px source). It has colour, sharp facets, and a full ring in view.
  - Second: the filigree band (20190507-144348-0). It shows craft detail but has little stone colour.
  - Third: the three-stone halo (6172235). It's lower resolution, on a grey ground.
- **Treatment, done in the proof:**
  - cut out with the isnet matting model [clean edge around the ring]
  - defringe [remove the white marble halo from the edge]
  - set into the vitrine with an overhead light pool, a contact shadow and a 10% floor reflection
  - every ring pixel is Classic's photo, labelled "photograph, enhanced"
- **Environmental interaction in the build:**
  - the light pool follows the pointer
  - a specular sweep runs across the metal through the ring's own alpha [a gleam passes over the silver]
  - two-layer parallax, ring against shadow
  - scroll lift and scale
  - glints only where the photo already has highlights
  - **No rotation**, because a photo can't turn honestly.
- **Upgrade path:** ask Amer, through David, for a 24-frame phone turntable of one ring. That gives a real 360 drag.

## 6. Bench photo
Full-bleed and cinematic, never oval. The source is only 314x235, so it's graded as film: dark grade, fine grain and a slow push-in, so the softness reads as atmosphere. A fresh photo is the real fix (STOP for David).

## 7. Section flow (reel pattern, business job, phone cost)
| Section | Reel pattern | Business job | Phone cost |
|---|---|---|---|
| Vitrine hero | product ritual hero, specular sweep | proves real work | 1 cut-out WebP under 250 KB |
| Bench film | pinned full-bleed, three scroll-scrubbed captions | proves craft and the maker | 1 JPEG under 180 KB |
| Pieces | orbit gallery of cut-outs on marble | shows range | 4 cut-outs under 150 KB each |
| Specials index | typographic index, hover or tap reveals the piece | price value, confirmed prices only | text plus lazy images |
| Repair proof | before/after drag with real pairs only; until then a kinetic service list | reduces the risk of handing over a family piece | none extra |
| Recognition | years light up as they enter | trust, years to confirm | text only |
| Visit | calm, motion stops | converts to a visit | text plus maps link |

## 8. Licences (checked 19 Dec 2026)
- GSAP: Standard No Charge licence. All of GSAP, plugins included, is free for commercial use. It excludes no-code animation builders that compete with Webflow.
- Lenis: MIT, darkroom.engineering.
- Magic UI: MIT (patterns only).
- Aceternity: client use is fine, but source redistribution is forbidden, so none of its code goes in a public repo.
- rembg: MIT. The isnet-general-use model is Apache 2.0 (re-verify).
- Fonts: SIL OFL.
- Classic's photos: owned by the business, so permission is needed before any public use.

## 9. Phone budget
- First view under 900 KB, LCP under 2.0 s on 4G [the main picture appears within two seconds]
- animate transform and opacity only
- no WebGL needed
- contrast: white on vitrine about 19:1, ink on marble about 13:1

## 10. STOPs for David
1. Type specimen pick.
2. Photo permission, and a fresh bench photo.
3. An optional turntable of one ring.
4. Confirm the tan hex, award years and hours.
