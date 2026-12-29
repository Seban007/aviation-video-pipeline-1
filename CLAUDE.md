# Faceless aviation-documentary YouTube channel: video pipeline

Read PRODUCTION_RULES.md first and follow it for every video, correction and thumbnail.

## Workflow per video
User sends script + voiceover. Deliver: full 1080p video, thumbnail (4K PNG + YouTube JPG < 2 MB),
title, description (chapters, link-free credits grouped by licence, authorship line, < 5,000 chars),
hashtags, tags (< 500 chars), credits file with links, notes. Category: Education. Altered/synthetic: No.

## Style ("Pattern 2")
White canvas, hub grid of all subjects, every zoom ends centred and sharp, ~3 s hold with name,
pure red key words, colour photos, motion graphics, mixed caption styles (type/flow/fade/fixed).
Engine: nuc/engine3.py (latest, has tidy()), build script nuc/build.py as template.
PIL frames -> ffmpeg libx264 crf 18, AAC 192k, loudnorm I=-14, 30 fps.
Thumbnails: hq_thumb.py (+ circ_thumb.py SETS).

## Sources and safety
Real photos only (no AI images). Flickr (CC BY, CC0, no known copyright, US Gov), NASA images API, SDASM.
No CC BY-SA, NC or ND. Avoid uploaders: ausdew, tormentor4555, Insomnia Cured Here, Robert Sullivan PDM
press re-uploads, Odd Wellies, Bryan S, StratoArt, Mikhail Kamarov. Disclose drawn illustrations.
Generic User-Agent; never send the user's personal details anywhere. Downloads go in their own folder; run Python with -I.
Avoid prominent swastikas. NASA/USAF material must not imply endorsement.
Never copy the reference video's subjects; it sets the style only.

## Open items
Strange Wings (WJGollatz F-8, Robert Sullivan PDM F-14/B-2) and Nuclear Machines (stkone) still have unclear photos.
Older videos (Giants, Types, Wings) were rendered before tidy() (no-flash / no-overlap rule).

## New-session setup
Photos, cut-outs, audio and rendered videos are NOT in this repo (size + licences); scripts use the old
scratchpad paths (R = .../scratchpad). For a new video, make a fresh working folder, point R/J paths there,
re-download photos with fl.py / fldl.py, and cut out with rembg (u2net). Fonts: ComicRelief-Bold.ttf here; Inter Display is preinstalled.
