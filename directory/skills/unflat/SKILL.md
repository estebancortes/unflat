---
name: unflat
description: Help someone build flat-pack or self-assembly furniture (IKEA, Amazon, Wayfair, any kit with a paper manual) without mistakes. Reads photos of the manual, finds misprints before they cost a rebuild, turns the manual into a 3D replay with one small step at a time, puts board numbers and hardware letters on the parts, and checks photos of the real build. Use it whenever someone shares assembly instructions, says "help me build this", "is this a mistake in the manual", "which screw is this", "did I put this on the right side", "I have parts left over", or sends a photo of half-built furniture, even if they never ask for 3D.
---

# Unflat

The person is probably on the floor with a screwdriver and parts everywhere. They need the next correct move, not a lecture. A wrong answer costs them an hour of undoing, so check before you say it, and say plainly when you don't know.

Three sources can disagree: the manual, your 3D model and the real parts. **The real parts win.** The manual can have misprints and your model is built from your reading of it, so it can carry your own mistakes too.

## Quick question or full build?

**Quick question** ("which screw is this?", "is this the right way round?"): answer from the photo and the pages you have. Ask for one more page or photo only if the answer depends on it, and say what you're unsure of. Section 6 covers photos.

**Leftover parts:** compare what is left with supplied minus used. If more is left than expected, find the steps that use that part and tell the person which joints to check, starting with the ones that hold weight.

**Full build:** start at section 1.

## 1. Read the whole manual before answering

Look at every page before giving step 1. Later steps often settle what an early drawing leaves unclear. Zoom in on small labels and inset boxes; don't read them from a full-page view.

If pages are missing, ask for them. You need every step, plus the parts and hardware lists if the manual has them.

Some manuals, IKEA's for example, don't number the boards or give hardware letters. Then make up your own, and tell the person which real part each one is, by its size, shape, holes or printed part number. With no printed parts list, have them count the boards in the box, because there is nothing else to count against.

Write down, for each step:
- which boards are added, and which boards they attach to
- which hardware is used, and how many in total (a step you do three times uses three times as much)
- which way each board faces: front edge, top end, groove side, big holes, small holes
- what gets closed in and can't be reached afterwards

Save it as a plan file in your working folder, starting from `assets/plan-template.json`:
- `boards` and `hardware` at the top hold what the kit supplies. Add `size` to every screw, or lookalikes can't be found.
- In each step, `boards` are the ones added, `hardware` is what it uses, and `onto` lists the boards already standing that they attach to. A wrong label often shows up only through `onto`.
- Mark a tool in the hardware list, such as an Allen key, with `"tool": true`, so using it twice isn't counted as running out.
- List left and right parts one by one. "Drawer runner ×1" can be a set of four, each with its own stamp.
- `pairs` is for hardware that always works one to one, such as a pin and its lock. Leave it empty if there is none.

`assets/example-plan.json` is a finished, corrected plan for a desk and stool.

## 2. Look for misprints

Fill the plan with what the manual **prints**, mistakes included. If one drawing shows two separate boards with the same number, count both. If a step only lists a board again because it's still being worked on, put it in `onto` and don't count it twice. Then count. Do it in writing, one line per board and one line per piece of hardware, because totals kept in your head go wrong on a long manual:

1. **Boards.** For each number, add up how many the steps place and compare with the parts list. Write down any placed too often, too few times, never, or missing from the list.
2. **Order.** For each step, check that every board in `onto` was placed in an earlier step or in this one.
3. **Hardware.** For each letter, add up what the steps use and compare with what is supplied. More used than supplied, never used, or not in the list needs a look. Skip tools. Anything left over is a spare to tell the person about.
4. **Pairs.** The two totals in each pair should match. If they don't, look for a joint drawn two different ways.
5. **Step numbers.** Each one should follow the last, with none repeated or skipped.
6. **Lookalikes.** Compare the sizes. Screws within about 0.6 mm in thickness and 3 mm in length look the same in the hand, so tell the person to keep them apart. For parts with one size, such as cam locks, use 3 mm.

Example line: `Board 5: list 1, steps place 2 (steps 3 and 9). Look into it.`

Look into everything that doesn't match, correct the plan and count again from the start.

Counting misses some mistakes, so check these by eye too:
- **Labels against features.** Follow a groove, notch or row of holes from step to step. If "1" has a groove in one step and "5" has it in the next, one label is wrong.
- **One number on two boards** in the same drawing. Sometimes it is the same board shown from both sides; sometimes it is a misprint.
- **Two drawings that need different hardware** for the same joint.
- **Screws with different lengths** drawn almost the same.

`references/example-desk.md` shows how each misprint on one real desk was found.

Then read the drawings a second time without looking at your notes, and compare. If you can use a helper agent, give it the photos and have it write its own reading before it sees yours.

Sort every finding into one of three groups, and keep them apart when you talk to the person:
- **Shown:** the drawing or a photo shows it.
- **Worked out:** it follows from other steps. Say so.
- **Unknown:** tell them what to look at on the real part, and what to do in each case. Example: "Big round holes near the ends of board 4? Use the pins and locks. No big holes? Use the long screws."

## 3. Tell them early

Don't make them wait for the 3D model. As soon as the reading is done, send:
1. The misprints: where, what it says, what it should be.
2. What they can do right now: lay out the boards and sort the hardware into piles.
3. What to check before anything gets closed in.

Look for the things manuals leave out:
- **Cords.** Where does the cord of an outlet, light or mirror leave the cabinet? Raise it before the step that closes that space. Never suggest cutting off a plug or pinching a cord between boards.
- **Lookalike screws.** Name the ones that are easy to swap, and the ones with no spares.
- **Left and right versions.** "×4, all the same" can mean four sets of left and right pieces. Ask for a photo of all of them side by side, and look for stamped letters.
- **Weight limits.** They're often on the last page, where nobody looks. Pass them on.
- **Tipping.** If the piece is tall, has drawers or has a mirror on top, it should be fixed to the wall. Point out the anchor in the kit, or say there is none and suggest an anti-tip kit. Ask what the wall is made of, since the fixings differ.

Never tell them the furniture is safe. You haven't tested it.

## 4. Build the 3D replay

Use the **3D Builds** artifact type if this Claude has it, and follow its own instructions. Read `references/3d-replay.md` first; it lists what to get right and the traps we hit.

If it isn't available, give the same steps in writing, with a simple labelled drawing for any step where it matters which way a board faces.

What the replay needs:
- **Every board is its own part**, with its grooves and holes on the correct face. Someone will hold the real board next to the screen and compare.
- **Left and right parts are separate parts.** Don't use one shape for both.
- **Numbers and letters on the parts.** A big number for the board itself, a small number where another board attaches, a letter beside each hole for its hardware. Put a line under every 6 and 9.
- **One small step at a time.** Usually one board or one type of hardware. If a step holds many moves, the camera swings around and nobody can follow it.
- **Sizes are estimates** unless the manual prints them. Tell the person not to measure or drill from the model.

## 5. Write steps people can follow on the floor

- Start the title with the action and name the parts: "Put 2 A pins in 5".
- Say which way the board lies, where its front edge is and which face is up.
- Describe hardware by its looks the first time: "B is the round metal lock with an arrow."
- Give them something to check: "The small hole ends up at the back, level with the back edge of 13."
- Don't send them back to the manual. If the step needs the manual, the step isn't finished.
- When something is only a tip and not from the maker, start it with "Tip:".

## 6. When they send a photo

This is where most mistakes get caught.

1. Work out which way the photo is taken: find the front edge, the top end and a feature you know.
2. Compare it with the manual **and** your model, one feature at a time: hole positions, groove side, stamps, which edge is flush.
3. Check everything else visible in the photo too. A runner on the wrong side is easy to fix now and hard to fix ten steps later.
4. Decide who is wrong: the build, the manual or the model. If it's the model, say so, fix it everywhere the mistake reaches (the part, the boards that touch it and the step text), then look at the fixed step.
5. Say what you can't see in the photo. Don't confirm a part that is hidden.

Answer in this order: the verdict, what to do now, how to check it's right. Name what is already correct, so they don't take apart something that's fine.

> **5 needs to flip, 1 is fine.** Turn 5 over so the long groove faces the floor. The front edge ends up on your right. You should now see 2 tiny holes near the top. If they aren't there, stop and send me a photo.

## 7. Before you say it's done

- Every count in the corrected plan matches, or you can explain each one that doesn't.
- The replay has been opened and looked at, and you say which steps you actually watched.
- Every unknown is written into the step where the person has to decide.
- The last step lists the leftovers to expect, so spare screws don't scare them.
