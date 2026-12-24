# Rule 15: Common-sense gate for every video

Adopted 23 Dec 2026 at David direction, after the storage reels showed containers passing through each other and glassware handled in ways no real person would. Ted's skill name for this gate: common_sense_video_gate. This file is the single source of truth.

## The rule

Nothing is shown to David until it passes this gate three times:

1. **Script:** before any prompt is written.
2. **Prompts:** before any credits are used.
3. **Final frames:** after the edit, on extracted frames and at quarter speed.

Ask of every scene: would a real person do this, in this order, with these objects? If not, rewrite the scene. Do not explain the flaw away, and do not leave it in with a note.

## The checklist

Mark each line PASS, FAIL or N/A for every scene. One FAIL blocks the video.

| # | Check | Write it into the prompt | Verify in the frames | If it fails |
|---|---|---|---|---|
| 1 | Container is covered and sealed before it moves (fridge, bag, table) | "Lid fully on from the first frame to the last" | Lid flush on the rim in first, middle and last frame | Start the shot with the container already placed |
| 2 | Lid comes off only when the container is still on a flat surface | "Container stands still on the table" | No tilt or carry while the lid is off | Cut: closed, then lid already resting beside it |
| 3 | Glass is held by its base or body, with two hands or a firm grip, never by the lid | "Both hands support the base" | Fingers under or around the body | Remove the carry, cut to it already placed |
| 4 | Glass is set down gently on a dry, stable, flat surface, never on an edge or knocking other glass | "Rests well inside the edge of a dry wooden board" | Clear margin to the edge, air around it | Reframe the still |
| 5 | No hot glass on cold or wet surfaces, no boiling food sealed at once | "Cooled food, dry board" | No steam under a closed lid | Use cooled food or a dish served cold |
| 6 | Food order is right: covered, fridge, bag if used, table, opened, eaten | One step per scene, in order | Compare scene order with the script | Reorder or add the missing step |
| 7 | Steam only after reheating or on freshly cooked food | State "no visible steam" as "cool, clear air above the food" | No steam on food from the fridge | Show reheating, or choose a cold dish |
| 8 | Bag: glassware is covered and sealed BEFORE it enters the bag, stays upright, has nothing on top of it, and the bag is closed. It is taken out and opened only once it stands still on a flat surface | "Sealed dish already rests level and upright inside, lid facing up, clips closed, empty space above it", then "hands touch canvas only" | Lid on, level and clipped in every bag frame. Bag shut at the end. Next scene shows the dish still sealed on the table before the lid comes off | Hard cut: sealed dish beside the open bag, then already inside. Never remove the bag just to avoid the check |
| 9 | Fridge door is open before a hand reaches in, and there is shelf space before placing | "Door already open, empty space on the shelf" | Door position, then the hand | Start with the door already open |
| 10 | Utensil is present before anyone eats | "Fork already in hand" | Fork visible in the first eating frame | Change the start still |
| 11 | Hands never pass through glass, lids, doors or food | "Fingertips press on the outside surface" | Quarter speed around every contact | Remove the contact |
| 12 | Nothing appears from nowhere, and everything at scene start is accounted for at scene end | List every object in the still | Count objects in first and last frame | Remove the extra object |
| 13 | Same meal, container, lid state and hands across each cut, unless a cut clearly explains the change | Reuse the approved still as reference | Put the last and next first frame side by side | Regenerate from the reference |
| 14 | Time of day matches the story and the light | Name the time and light | Compare shadows and window light | Regrade or regenerate |
| 15 | Solid objects never merge, pass through, melt or change size | Keep them apart, or use one object | Look for lost edges in every frame | Use a still with camera or light movement |
| 16 | Glass: no doubled reflection, vanished wall or extra lid | "Matte surroundings, one soft window highlight" | Trace the rim and corners in three frames | Use a still with camera or light movement |
| 17 | No plastic in a glass story, and no eco, biodegradable, health or safety claim without a cited source | "Clear glass body and clear glass lid" | Check frames, voice, captions, labels and post | Remove it |
| 18 | No exact number of containers in voice, captions, labels or post | Say "your glass" or "the set" | Read all copy once for numbers | Reword it |
| 19 | Anatomy is right: five fingers, natural joints, right number of hands | "One hand, five fingers, relaxed grip" | Count fingers in three frames | Regenerate or remove the hand |
| 20 | Label dot stays on its part, and the line is solid | Tracked callout, one image | Early, middle and late frame per label | Track again |
| 21 | "Sealed" must be believable: the lid has a visible clip, clamp or tight fit. A lid that only rests on the rim is not sealed | "Glass lid held down by closed steel clips" | Clips visible and closed until the table scene | Change the master image |
| 22 | Chilled food stays cold on the way to being eaten | Show or suggest a fridge at the destination, or a cool pack beside the glass, never on top | A believable cold step exists between home and table | Add the cue, or choose food that keeps at room temperature |

## How to check final frames

`ffmpeg -i final.mp4 -vf "fps=8,scale=270:-1,tile=8x8" frames-%02d.png`

Then watch once at normal speed, once at quarter speed and once on mute.

## Prompt note for Seedance models

Several prompt guides report that Seedance ignores negative prompts and that naming a fault can cause it. Write what should be seen, in about 60 to 100 words. Keep "avoid" lists for tools that have a real negative field.

## What to show David

One line with the result: "Common-sense gate: script PASS, prompts PASS, frames PASS", plus any scene that was rewritten and why. If frames have not been checked, say so. Never write PASS for a stage that has not happened.

## Add new failures here

- 23 Dec 2026: containers passed through each other when nesting was generated in one take.
- 23 Dec 2026: more containers appeared than planned.
- 23 Dec 2026: glassware going into a bag must be covered, sealed and upright.
- 23 Dec 2026: the bag scene was removed and marked N/A instead of being shown correctly. If David corrects an action, show it done right. N/A is only for things the story never needed.
- 23 Dec 2026: a "sealed" lid was only resting on the rim. It now needs a visible closure.
