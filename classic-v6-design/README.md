# Classic Jewellery v6: whole new design (concept, internal review)

The brief (CLASSIC-WHOLE-NEW-DESIGN-2026-12-19.md), sharpened into expert terms. The plain meaning is in brackets.

- **Composition:** a full-bleed product stage, then a pinned editorial sequence, an orbit gallery, kinetic type, and a calm close. [the order and placement of the big pieces on each screen]
- **Typography:** Bodoni Moda (high-contrast editorial serif, SIL OFL) with Manrope (geometric sans, SIL OFL). Cormorant is retired. [the fonts and how they're sized]
- **Hierarchy:** one dominant headline per screen, a tan small-caps kicker, quiet captions. [what you read first, second and third]
- **Interactive product stage:** the ring reacts to its environment. [the ring responds to what you do]
  - Drag-to-turn **scroll scrub** with **inertia**. [you spin it and it keeps gliding, then settles]
  - Idle sway on load. [it moves before you touch anything]
  - Pointer-led **parallax tilt** and a moving spotlight with a counter-moving contact shadow. [light follows your hand, the shadow moves away]
  - On scroll, the ring turns, scales down and lifts. [it reacts to scrolling too]
  - **Headline weave** using a near-half occlusion mask. [the band passes in front of the words]
  - Twinkling **facet glints**. [sparkles on the stones]
  - Three lighting environments: Studio, Candlelight, Midnight. [change the room's light]
- **Choreography:**
  - First second: blur-to-sharp word rise and the ring fading in. [what moves first]
  - A pinned "ritual" film sequence on the bench photo, with **scroll-scrubbed** captions and pointer parallax.
  - An **orbit gallery** with depth falloff and drag inertia.
  - **Kinetic type** service marquees moving opposite ways.
  - An awards timeline that lights up as it enters the screen.
  - A **magnetic** call pill. [the button leans toward your pointer]
- **Feathered masks** on every photo, and tonal section joins, with no rules, boxes or frames. [edges fade softly into the page]
- **Environmental colour matching:** the pieces section is toned to the photos' own marble (#D7D8DB). [the background matches the photo so the edges disappear]
- **Provenance labels:** real photos credited to classicjewellery.ca, marked "enhanced for clarity" and "permission needed". The ring is a labelled reconstruction. [where each picture came from, honestly stated]
- **Accessibility:** contrast is white on #0E0C08 or #1E1A12 and black on the marble. Reduced motion is honoured, slower but still moving. A pause control covers all motion. Tap targets are 44px or larger.

## Assets
- Ring frames and masks: from classic-v5-render-v2 in this repo.
- Classic's photos (bench 8986800, blue halo 20200306-165247, filigree 20190507-144348-0, three-stone 6172235) are **not** in this public repo, because they belong to the business. They're used only in the private preview, upscaled with Lanczos and an unsharp mask (not AI). The bench original is only 314x235, so it's soft. A new photo from Amer would fix that.

## Licences
All code is new, with no copied code. I studied Magic UI (MIT) and Aceternity patterns. Aceternity's licence allows client sites but forbids redistributing its source, so none of its code is here. The Lighting Store template (MIT) informed the section rhythm only. Fonts: SIL OFL via Google Fonts.
