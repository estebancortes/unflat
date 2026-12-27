# Unflat

**A Claude skill for building furniture with a confusing manual.**

Send Claude photos of the manual. It finds the mistakes and makes a 3D replay you can follow one part at a time.

![Every part of a vanity desk laid flat, then coming together](media/build.gif)

This is the desk we built with it. The manual had seven misprints. [Read the full story](BREAKDOWN.md).

## What it does

**Finds the misprints.** It counts every board and screw in every step and compares them with the parts list. This is what it found in our manual:

![The counting check listing 10 things to look into](media/check.gif)

**Puts the numbers and letters on the parts,** so you don't have to keep going back to the book.

![Board 5 turning around, with numbers and letters on both sides](media/labels.gif)

**Checks your photos.** Send one when something looks off. Claude tells you if it's your build, the manual or its own 3D model that's wrong.

## Install

1. [Download unflat.zip](https://github.com/estebancortes/unflat/raw/main/unflat.zip)
2. In the Claude app, open **Plugins** in the sidebar, click **Add**, then **Upload plugin**, and pick the zip. If your sidebar says **Customize** instead, go to **Customize > Skills**, click **+**, then **Create skill** and **Upload a skill**.

**In Claude Code,** run these two commands:

```
/plugin marketplace add estebancortes/unflat
/plugin install unflat@corteslabs
```

## Use it

Take a photo of every page of the manual, including the parts list. Send them all and write:

> Help me build this. Find any mistakes in the manual and make me a 3D replay.

## Good to know

- The 3D replay uses Claude's 3D Builds. If yours doesn't have it, Claude will tell you and give you written steps with simple drawings.
- Claude can misread a drawing. If the real part looks different from the screen, stop and send a photo.
- Board sizes in the 3D model are estimates. Don't measure or drill from them.
- It can't tell you if the furniture is safe. Fix anything tall, or with drawers, to the wall.
- We've used it on our desk, and tested the counting on one small end table. If it gets something wrong on yours, open an issue and tell us.

## What's in here

| | |
|---|---|
| [`unflat/`](unflat) | The plugin, with the skill inside |
| [`unflat.zip`](unflat.zip) | The skill, ready to upload to the Claude app |
| [`BREAKDOWN.md`](BREAKDOWN.md) | What we found, what went wrong and how it got better |
| [`example/`](example) | Our desk's manual as printed, mistakes included, to try the counting check on |

Try the check yourself:

```bash
python3 unflat/skills/unflat/scripts/check_plan.py example/desk-as-printed.json
```

Free to use, change and share under the [MIT License](LICENSE).

Made by CORTÉSLabs ([@cortes.labs](https://www.instagram.com/cortes.labs/))
