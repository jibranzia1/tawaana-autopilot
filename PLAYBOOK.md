# Tawaana content playbook

The rules every weekly batch follows. The weekly generator reads this file first.

## Brand facts (only claim what is here)

- Product: super lightweight iron body with PFOA-free granite non-stick coating, wooden handle with hanging loop.
- Range: Tawa (12", 13", 14"), Fry Pan (20–30cm), Hot Plate (12", 13", 14"). Sets: Starter Set (tawa + fry pan) and Complete (Jahez) Set (tawa + fry pan + hot plate).
- **Tawaana does NOT sell a karahi, wok, handi, pot or any glass lid.** Never show, name or imply one, not even in the background or as a gift. Only these three pieces exist:
  - Tawa: flat, almost no rim.
  - Fry pan: deep with sloped sides.
  - Hot plate: wide and shallow with a low straight rim, flatter than the fry pan.
- What every piece looks like: black granite coating with white speckles, a riveted wooden handle on a short steel neck, two steel rivets, a steel hanging ring at the end of the handle. No lids, no plastic or red handles, no steel bodies.
- No seasoning needed. Won't rust. Won't warp on high flame. Even, steady heat.
- Works on gas and electric stoves. Dishwasher safe, hand wash recommended.
- 1-year replacement warranty: peeling, cracks, warping, manufacturing defects.
- Never say "cast iron" or "heavy". The line is "Iron, made light." / "super lightweight iron".
- Care rules (from the care guide): low-to-medium flame, preheat 1–2 min; wooden or silicone spatula only; let it cool before washing; soft sponge, no steel wool; dry fully and hang by the loop; a few drops of oil, no aerosol spray; keep the wooden handle away from ovens and open coal.

## What posts are for

Organic only: features and reasons to buy. No prices, discounts, codes, "sale", "limited time" or urgency.
Soft call to action only: "tawaana.com" or "link in bio". Validation warns on salesy words.

## Voice

Warm, confident, desi kitchen. Plain English with short Roman Urdu lines ("Subah ka paratha", "Har ghar ki zaroorat").
Short sentences. One idea per slide. No emoji walls (max 2 per caption). No exclamation spam.

## Weekly mix (7 feed posts at about 7:45 PM PKT, plus 14 stories)

| Day | Format | Pillar |
|---|---|---|
| Mon | Reel | Hero cooking moment (tawa) |
| Tue | Carousel | Why Tawaana / comparisons / myth-busting |
| Wed | Static | Single feature close-up |
| Thu | Reel | Second product in action (fry pan / hot plate) |
| Fri | Carousel | Care, tips, recipes |
| Sat | Static | Lifestyle / ease of use / gifting (no offers) |
| Sun | Reel | Family meal / weekend cooking |

Rotate products across weeks so each gets at least one hero moment a fortnight.

**Coverage rule (fully automatic, no empty days):** the content autopilot checks every day. When the last date in `queue/*.json` is 4 days or less away, it makes the next batch: from the day after that last date through the first Sunday at least 6 days later (7–13 days of content), using the weekday mix above. The week id is the ISO week of the batch's last day (e.g. 5–15 Nov → `2026-W46`). It builds, checks and merges the batch itself, at least 2 days before content would run out. Example: week 45 ends Wed 4 Nov, so the run on Sat 31 Oct makes Thu 5 – Sun 15 Nov (11 posts, 22 stories); the next run is about Wed 11 Nov for 16–22 Nov.

## Stories (2 a day, Instagram + Facebook)

- **1 PM, midday story** (`"slot": "midday"`, `"layout": "tip"`): one full-bleed 9:16 photo with a short tip, feature or "did you know". Composite one 9:16 frame (real product + AI plate/food, see Visual rules). Keep text short: kicker, 2-line headline, one sentence. Leave `position` unset so the text sits in the lower block and the pan stays clear in the upper half.
- **8 PM, evening story** (`"slot": "evening"`, `"layout": "post"`, `"from_post": "<post id>"`): repurposes that day's feed post. Reels become an 8-second clip with "New reel" pills; carousels and statics become a card of slide 1 with "Swipe through it on our profile". Optional `headline` overrides the post title.
- Stories are plain images or clips. The Graph API can't add link, poll or music stickers, so the call to action is the handle (`@tawaanapk`) or tawaana.com in the frame.

## Visual rules: real product, AI scene (since Dec 2026)

Jibran's direction (8 Dec 2026): fully AI posts looked "way too much AI". Every product in every frame is now a cut-out of the REAL product photo, never generated. AI only makes the background and the food.

- **Pans:** `scripts/compose.py` places the real cut-outs (tawa, fry pan, hot plate; hosted URLs in the script) untouched, with drop and contact shadows, warmth, vignette and grain. Never ask an image model to draw the cookware.
- **Everything is shot straight down (90° overhead flat lay)**, because the product photos are top-down. Plates and food must be overhead too, or the perspective breaks.
- **Background plates** (Higgsfield, model `auto`): "Photograph shot straight down from directly overhead (90 degree top-down flat lay) of <surface>. Only around the edges: <props>. The large centre area is completely empty. <light>, realistic phone photo, slight grain. No pans, no pots, no text, no logos." 4:5 for feed, 9:16 for Reels and stories. Good surfaces: matte black gas cooktop (one burner lit low blue), walnut dining table, dark granite counter, beige stone counter, linen breakfast table, off-white zellige tile wall with a steel hook rail (for "hang it" shots).
- **Food** (Higgsfield, 1:1): "Top-down overhead photo of <dish> isolated on a plain pure white background, sharp food photography. Nothing else in frame. No plate, no pan, no text." Then `python scripts/compose.py cutout in.png out.png` (needs `pip install "rembg[cpu]"`).
- **Placement** (matches the renderer's text blocks; see the compose.py docstring): 4:5 cover/static → pan low (centre ~540,880, angle -140); 4:5 text slide → pan high (~540,470); 9:16 Reel scenes and midday stories → pan ~520,690, angle -50, diam 900–1000, and leave `position` unset (text goes in the lower block). Food sits inside the pan at the default width so a clear band of granite shows all round.
- **Reels (since 9 Dec 2026): realistic luxury video from the real product.** Jibran asked for "full realistic with modern and luxury with actual products". One Seedance 2.5 generation per Reel: `model seedance_2_5`, `mode omni_reference`, 12 s, 720p, 9:16, `generate_audio` true (about 84 credits; budget is under ~150 credits per Reel including retries).
  - `start_image` = a 9:16 compose.py frame of the real pan on a **luxury kitchen plate** (matte black hob with a brushed-brass burner set in black or green-black marble, brass/ceramic props at the edges, warm window light). Pan centre ~[540,890], diam ~1080 (fry pan) / ~1120 (hot plate), angle -50.
  - `image_references` = two of Jibran's real top-down product photos of that piece (Higgsfield media: fry pan f865bbf1-8268-4613-8256-e79d761518f2, 227c205e-f82d-48a5-be84-996222d8d38b; hot plate 7415fe02-9025-4ba2-a711-d60882024053, cd28d02a-513a-4437-9de9-860430d847f5; for the tawa upload two from the same photo set).
  - Prompt: "three shots with hard cuts, 4 seconds each", the pan described EXACTLY (shape name, matte black granite with fine white speckles, riveted wooden handle on a short steel neck, hanging ring, "never change its shape… no lid"), the luxury setting, then Shot 1 / Shot 2 / Shot 3 lining up with the brief's three scene texts, "hands only, no faces", "realistic, editorial food film, not glossy or CGI", "Sound: sizzle and quiet ambience only, no music, no speech".
  - Cut the 12 s result into three 4 s scene clips (ffmpeg `-ss 0/4/8 -t 4`) and use them as the scene `src`s; cover = a still from shot 2 or 3.
  - QA every shot against the real photos: same pan shape, speckled coating, wooden handle with steel neck. If one shot drifts, regenerate only that shot (Seedance 2.5, 4–5 s, start_image = a frame from the good part) rather than the whole Reel. Never post a shot with a wrong pan, a lid, a karahi/wok, a face, or warped hands.
- **Hosting:** upload finished JPG/MP4 with Higgsfield `media_upload` → `curl -X PUT` → `media_confirm`, and use the `d2ol7oe51mr4n9.cloudfront.net/...` read URL as `src`.
- One product per shot, matching the dish: roti/paratha/cheela on the tawa, eggs/kebab/frying in the fry pan, tikka/grills/shallow cooking on the hot plate. Product over food: the pan is the biggest thing in frame.
- No hands or faces (they can't be composited convincingly overhead). No lids, karahi, wok, pot or handi anywhere, including in plates.
- QA: look at every composite before pushing. Reject food bigger than the pan, pans under text, anything not overhead, or visible cut-out halos.

## Brief format

`briefs/<YYYY>-W<ww>.json` on branch `week/<YYYY>-W<ww>`:

```json
{
  "week": "2026-W45",
  "default_time": "19:30",
  "posts": [
    {"id": "2026-11-02-paratha-reel", "date": "2026-11-02", "type": "reel", "pillar": "hero", "title": "...",
     "scenes": [{"src": "<clip url>", "kicker": "...", "text": "Headline with *copper italic*", "sub": "...",
                 "position": "lower|upper", "duration": 4.6}],
     "end_card": {"headline": "...", "sub": "..."},
     "cover": {"src": "<image url>", "kicker": "...", "headline": "..."},
     "caption": "...", "hashtags": ["#Tawaana", "..."]},
    {"id": "...", "type": "carousel", "slides": [
       {"src": "<image url>", "layout": "cover|text|table|closing", "kicker": "", "headline": "", "body": "",
        "number": "01", "table": {"cols": ["", "Tawaana", "A", "B"], "rows": [["Row", "yes", "no", "yes"]]}}]},
    {"id": "...", "type": "image", "slides": [{"src": "...", "layout": "cover", "...": "..."}]}
  ],
  "stories": [
    {"id": "2026-11-02-story-midday", "date": "2026-11-02", "slot": "midday", "layout": "tip", "src": "<9:16 image url>",
     "position": "lower|upper", "kicker": "...", "headline": "...", "body": "..."},
    {"id": "2026-11-02-story-evening", "date": "2026-11-02", "slot": "evening", "layout": "post", "from_post": "2026-11-02-paratha-reel"}
  ]
}
```

`*word*` renders in copper italic. `\n` breaks a line. Captions: hook line first, 3–6 short lines, soft CTA, hashtags are appended from the `hashtags` list (5–8 tags).
