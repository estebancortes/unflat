# Unflat

A Claude skill for building furniture that comes with a confusing manual. Made by CORTÉSLabs (@cortes.labs).

## What it does
- Reads photos of your manual and looks for misprints
- Tells you which screws look alike and which have no spares
- Makes a 3D replay you can follow one part at a time
- Puts the board numbers and hardware letters on the 3D parts
- Checks photos of your build and tells you what to fix

## Install
**Claude app:** download [unflat.zip](https://github.com/estebancortes/unflat/raw/main/unflat.zip). Open **Plugins** in the sidebar, click **Add**, then **Upload plugin**, and pick the zip. If your sidebar says **Customize** instead, go to **Customize > Skills**, click **+**, then **Create skill** and **Upload a skill**.

**Claude Code:** run `/plugin marketplace add estebancortes/unflat`, then `/plugin install unflat@corteslabs`.

## Use it
Take a photo of every page of the manual, including the parts list. Send them all and write:

> Help me build this. Find any mistakes in the manual and make me a 3D replay.

While you build, send a photo when something looks different from the screen.

## Good to know
- The 3D replay uses Claude's 3D Builds. If yours doesn't have it, Claude will tell you and give you written steps with simple drawings.
- Claude can misread a drawing.
- Board sizes in the 3D model are estimates. Don't measure or drill from them.
- It can't tell you if the furniture is safe. Fix anything tall, or with drawers, to the wall.
