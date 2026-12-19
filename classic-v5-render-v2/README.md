# Classic Jewellery ring render v2 (concept, internal review)

Ray-traced reconstruction of the white three-stone halo ring from Classic Jewellery's Design Gallery (6172235_orig.jpg). Not yet confirmed by the owner. Stone sizes are estimated.

## What changed from v1
- Front three-quarter camera looking down at about 60 degrees, 135 mm lens, so the centre round reads as a true round.
- Real dispersion. v1 had none: Blender 5.3's Glass BSDF has no dispersion input. v2 uses the Principled BSDF: transmission 1, IOR 2.417, Abbe 55.3, dispersion scale 1.25.
- Dispersion adds a warm-green tint. wb2.py removes it on diamond pixels only, using a diamond mask pass, and keeps bright fire. The metal is not touched.
- Smaller trillions (5.3 mm), seven 0.9 mm pave stones per outer edge with beads, and finer rails.
- Narrow dome strips, 34 small sparks, neutral white lights and a neutral reflection world. The page supplies the #1E1A12 stage.
- 16 transparent sway frames at 1080x810, plus 16 near-half masks for the headline weave. The hero still is 1440x1080.

## Rebuild
pip install --break-system-packages bpy pillow numpy
python3 ring2.py OUT W H SAMPLES ANGLE [full|mask|dia] [x0,x1,y0,y1 crop]
./batch2.sh, then ./post.sh  (about 50 minutes on 2 CPU cores)

## Page
index.html draws the full frames, then the headline, then the frames cut to the near-half mask, so the band passes in front of the words. The hero still shows until all frames load. Motion starts on load. Under Reduce Motion it keeps moving, slower. A pause pill is always there. There are no boxes: feathered masks, pills and gradient joins only.

## Licences (known, re-verify)
Blender and bpy: GPL. Renders belong to whoever made them. Pillow: HPND. NumPy: BSD. Fonts: SIL OFL. All the code is new, with no third-party code and no 21st.dev code. The reference photo belongs to the business and is not in this package.
