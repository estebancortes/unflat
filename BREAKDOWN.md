# How we built a desk with Claude and a bad manual

We had a vanity desk and stool to build: 45 boards, 28 steps, and a manual with mistakes in it. We sent Claude 19 photos of the manual. The first 3D replay was ready about 20 minutes later. We kept fixing it while we built, and ended on version 10.

## What we found in the manual

| Where | It says | It should be |
|---|---|---|
| Step 2 | Boards 1 and 5 | The labels are swapped |
| Step 2 | Two boards are 4 | The front one is 7 |
| Step 4 | The back board is 7 | It's the second 6 |
| After step 5 | Step 5 again | Step 6 |
| Step 8 | Two boards are 12 | One board, seen from both sides |
| Step 25 | The stool legs are 30 | They're 29. 30 is the seat |
| Parts list | One board 28 | You need two |

The manual also draws two ways to attach board 4: pins in step 1, screws in step 2. The real board takes the screws.

It leaves things out too. It never shows where the outlet's cord comes out, and there's nothing to fix the desk to the wall.

## What went wrong while we built

| What happened | Why | Fix |
|---|---|---|
| Board 5 had a long groove the book didn't show | The book draws the other side | We flipped 5. The replay now says which way it faces |
| Our drawer runners weren't all the same | There are left and right ones. **Claude had used one shape for both** | Version 5 has both |
| We had to zoom in and out by hand | Each step had too many moves | Version 6 has 100 short steps with close-ups |
| We kept going back to the book | The 3D parts had no labels | Version 7 has the numbers and letters on the parts |
| A 6 looked like a 9 | The view was upside down | Version 8 has a line under every 6 and 9 |
| Two runners were on the wrong side | The book draws only one kind | Version 9 shows the letters stamped on the metal: CL for left, CR for right |
| Board 15 didn't match the 3D | **Claude had the pins front to back** | Our boards were right. Version 10 fixes the model |

## The skills it took

- **Reading drawings:** which way a board faces, where the holes are
- **Counting:** every board and screw in every step, against the parts list
- **3D modeling:** 274 separate pieces
- **Teaching:** one move at a time, in plain words
- **Checking photos:** the real board against the book and the 3D
- **Saying when it's not sure,** and what to look for on the real part

## What the skill adds

- **A counting check.** Give it our desk as printed and it flags six of the seven misprints, plus the mix-up on board 4. Counting can't find the swapped 1 and 5, so Claude also compares how each board looks from one step to the next.
- **A warning about screws that look alike,** and which ones have no spares.
- **Left and right parts.** Claude asks for a photo of them side by side.
- **Cords and wall straps.** Claude looks for what the manual leaves out and tells you early.
- **Help halfway through.** You can send one photo, or ask about leftover screws.
- **Manuals with no numbers.** Claude makes up its own labels and tells you which part is which.
- **The real part wins.** If your board and the 3D disagree, Claude checks its own model too.

## Then we tried it on another manual

We gave it the manual for a small end table with one drawer. That manual has no counting mistakes, but the first run raised 8 false alarms: it counted boards twice when a step only mentioned them again, and it thought the Allen key ran out. We fixed that and ran it again. No false alarms, and it still catches the same mistakes in our desk's manual.

It also warned about two pairs of parts that look alike: bolts that are only 3 mm different in length, and two sizes of round lock.
