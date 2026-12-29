<img src="media/logo.png" width="96" alt="Unflat logo: a U made of three boards">

# Unflat

Unflat is a Claude plugin that helps you build flat-pack furniture. Send Claude photos of the manual. It looks for misprints and shows you the build in 3D, one part at a time.

![Every part of a vanity desk laid flat, then coming together](media/build.gif)

## The story

We were building a desk and the manual was confusing. So we took photos of every page, sent them to Claude and said, "Help build this. Make no mistake."

Claude looked at the photos and told us the manual had the mistakes. It had the wrong numbers on some of the boards, and it called two different steps "step 5".

So Claude made the desk in 3D, and we followed that instead of the book. When something looked off, we sent a photo. That's how we found out we had put two of the metal rails for the drawers on the wrong side. We swapped them and kept going.

One time it was Claude who got it wrong. The 3D didn't match our boards, so we sent a photo, and Claude fixed the 3D.

Building it this way was easier, faster and safer, and we didn't damage the furniture.

We posted a video about it and it went viral, with 100k views. So we decided to share Unflat with people who might find it interesting.

[See every misprint and what we fixed](BREAKDOWN.md)

## What it does

**Finds the misprints.** It counts every board and screw in every step and compares them with the parts list. In our manual it flagged 10 things to check, and six of the seven misprints were in there:

![The counting check listing 10 things to look into](media/check.gif)

**Puts the numbers and letters on the parts,** so you don't have to keep going back to the book.

![Board 5 turning around, with numbers and letters on both sides](media/labels.gif)

**Checks your photos.** Send one when something looks off. Claude tells you if it's your build, the manual or its own 3D model that's wrong.

## Install

1. [Download unflat.zip](https://github.com/estebancortes/unflat/raw/main/unflat.zip)
2. In the Claude app, open **Plugins** in the sidebar, click **Add**, then **Upload plugin**, and pick the zip. If your sidebar says **Customize** instead, go to **Customize > Skills**, click **+**, then **Create skill** and **Upload a skill**.

**If you use Claude Code,** run these two commands instead:

```
/plugin marketplace add estebancortes/unflat
/plugin install unflat@corteslabs
```

## Use it

Take a photo of every page of the manual, including the parts list. Send them all and write:

> Help me build this. Find any mistakes in the manual and show me the steps in 3D.

## Good to know

- The 3D view uses a Claude feature called 3D Builds. If your Claude doesn't have it, you'll get written steps with simple drawings.
- Claude can misread a drawing. If the real part looks different from the screen, stop and send a photo.
- Board sizes in the 3D model are estimates. Don't measure or drill from them.
- It can't tell you if the furniture is safe. Fix anything tall, or with drawers, to the wall.
- We've used it on our desk, and tested the counting on one small end table. If it gets something wrong on yours, [tell us on GitHub](https://github.com/estebancortes/unflat/issues).

## What's in here

| | |
|---|---|
| [`unflat/`](unflat) | The plugin, with the skill inside |
| [`unflat.zip`](unflat.zip) | The file to upload to the Claude app |
| [`BREAKDOWN.md`](BREAKDOWN.md) | What we found, what went wrong and how it got better |
| [`example/`](example) | Our desk's manual as printed, mistakes included, to try the counting check on |

If you're comfortable with a terminal, try the counting check yourself:

```bash
python3 unflat/skills/unflat/scripts/check_plan.py example/desk-as-printed.json
```

Free to use, change and share under the [MIT License](LICENSE).

Made by CORTÉSLabs ([@cortes.labs](https://www.instagram.com/cortes.labs/))
