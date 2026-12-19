# Classic Jewellery v5 ring render (concept, internal review)

Ray-traced reconstruction of the white three-stone halo ring from Classic Jewellery's Design Gallery (6172235_orig.jpg). Not yet confirmed by the owner. Stone sizes are estimated.

## Rebuild
pip install --break-system-packages bpy pillow   (Blender 5.3 as a Python module, Cycles CPU)
python3 ring.py out.png WIDTH HEIGHT SAMPLES ANGLE   (hero: 1600 1200 400 0, about 6 min on 2 cores)
python3 compose.py out.png stage.png   (preview on #1E1A12; the site uses the alpha PNG/WebP directly)
./batch.sh   (hero plus 16 sway frames, -36 to +36 degrees)

## In the page
index.html plays f00 to f15 as a ping-pong sway on a canvas, blending neighbouring frames, on load with no tap. A pause button is always there. Under Reduce Motion it keeps moving, but slower. Everything is feathered (radial masks, pill buttons, gradient section joins), with no rectangular frames.

## Licences (known, re-verify)
Blender and bpy: GPL. Blender says renders belong to whoever made them. Pillow: HPND. Inter and Cormorant Garamond: SIL OFL via Google Fonts. ring.py, compose.py and index.html: written for David, with no third-party code. No 21st.dev code is used.
