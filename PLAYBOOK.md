# Tawaana content playbook

The rules every weekly batch follows. The weekly generator reads this file first.

## Brand facts (only claim what is here)

- Product: super lightweight iron body with food-grade, PFOA-free granite non-stick coating, wooden handle with hanging loop.
- Range: Tawa (12", 13", 14"), Fry Pan (20–30cm), Hot Plate (12", 13", 14"). Sets: Starter Set (tawa + fry pan) and Shaadi Gift Set (tawa + fry pan + hot plate).
- **Tawaana does NOT sell a karahi, wok, handi, pot or any glass lid.** Never show, name or imply one, not even in the background or as a gift. Only these three pieces exist:
  - Tawa: flat, almost no rim.
  - Fry pan: deep with sloped sides.
  - Hot plate: wide and shallow with a low straight rim, flatter than the fry pan.
- What every piece looks like: black granite coating with white speckles, a riveted wooden handle on a short steel neck, two steel rivets, a steel hanging ring at the end of the handle. No lids, no plastic or red handles, no steel bodies.
- No seasoning needed. Won't rust. Won't warp on high flame. Even, steady heat.
- Made for gas stoves (product cards say "Made for gas stoves" since 24 Dec 2026). Never claim electric or induction. Recommend hand washing; never claim dishwasher safe (not proven).
- 1-year replacement warranty: peeling, cracks, warping, manufacturing defects.
- Never say "cast iron" or "heavy". The line is "Iron, made light." / "super lightweight iron".
- Care rules (from the care guide): low-to-medium flame, preheat 1–2 min; wooden or silicone spatula only; let it cool before washing; soft sponge, no steel wool; dry fully and hang by the loop; a few drops of oil, no aerosol spray; keep the wooden handle away from ovens and open coal.

## What posts are for

Organic only: features and reasons to buy. **Hard rule (31 Dec 2026): never promote prices, sales, discounts, codes, offers, free delivery or urgency on feed posts, carousels, Reels, TikTok or YouTube.** Stories are the only exception and may mention a price or offer.
Soft call to action only: "tawaana.com" or "link in bio". The build now fails any non-story post with price or sale wording (caption or on-image text).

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

## Content mix (since 20 Dec 2026): think like a social media manager

Jibran (20 Dec 2026): mix product marketing with Pakistani viral/meme moments and events like Quaid Day. Every week of 7 feed posts is about **50% product (3–4), 30% trend/meme (2), 20% event/day (1–2)**. When there is no event that week, the slot goes to product. Keep the weekday formats above; any format can carry any pillar.

**Every post still sells the product.** A meme or event post is only allowed when the tawa, fry pan or hot plate is the hero of the visual and the joke or greeting lands back on it. All visual rules still apply (real product cut-outs, no karahi/wok/handi/pot/lid, no AI faces; real-shoot footage of our model is allowed, see below).

### Trend and meme posts (pillar `meme`), family-safe desi humour
- Each batch, web search what is trending in Pakistan right now (Instagram/TikTok Pakistan trends, viral phrases, cricket moments, weather, wedding season, load-shedding, gas pressure, exams, Ammi/rishta jokes). Pick only safe, broadly relatable ones.
- Make it ours: recreate the format with our own composited visual and our own text. Never copy a meme image, screenshot, trending audio, film still or another creator's content.
- Formats that work: "POV:" relatable lines, "Ammi vs me", "Expectation vs reality" (sticky purana tawa vs Tawaana), "Tag the friend who…", "Desi kitchen rules", "Rate my paratha 1–10", "Things only desi moms say", text-on-image punchlines in Roman Urdu.
- **Safety filter (skip the trend if any applies):** politics, politicians, parties, military, religion or sects, real celebrities or influencers or their faces, tragedies, accidents, protests, ethnic or provincial jokes, gender put-downs, body shaming, anything sexual, swearing, competitor brands, anything about Indian or other nations beyond friendly cricket banter. Don't mock customers. When in doubt, skip and post product.

### Event and day posts (pillar `event`)
Verify each date by web search before using it (moon-sighted dates move). Post on the day, or 1–3 days before for food occasions. Greeting first, product second, never salesy.
- National: Quaid Day (25 Dec), Pakistan Day (23 Mar), Independence Day (14 Aug), Iqbal Day (9 Nov), Kashmir Solidarity Day (5 Feb, respectful greeting only), Defence Day (6 Sep, respectful greeting only). Never show the Quaid's or Iqbal's face, and never make a joke on national or solemn days. Green and white props, jasmine (national flower) or a small crescent-star motif are fine.
- Religious: Ramadan (sehri and iftar recipes on the tawa and fry pan), Chaand Raat, Eid ul Fitr, Eid ul Adha (BBQ, tikka and kaleji on the hot plate), Christmas greeting to Pakistani Christians (25 Dec, alongside Quaid Day), Diwali and Holi greetings are fine. Greeting tone only: no religious rulings, verses or jokes.
- Cricket and culture: PSL, Pakistan matches and Pak vs India (friendly "match wala snack" posts, no trash talk), wedding/shaadi season (Shaadi Gift Set), Basant, first winter cold, monsoon (pakoray), Mother's/Father's Day, World Food Day.
- Sale days: White Friday, 11.11, 12.12, Black Friday. **Feed posts, Reels, TikTok and YouTube still carry no prices, codes or "sale" words; a story may announce the offer.** Use "gift a kitchen upgrade", "the set everyone's asking for", "link in bio". Paid ads handle offers.

### Stories
Midday stories can carry a quick meme or poll-style line ("Team gol roti ya team map roti?") once or twice a week; evening stories still repeat the day's feed post.

## Stories (2 a day, Instagram + Facebook)

- **1 PM, midday story** (`"slot": "midday"`, `"layout": "tip"`): one full-bleed 9:16 photo with a short tip, feature or "did you know". Composite one 9:16 frame (real product + AI plate/food, see Visual rules). Keep text short: kicker, 2-line headline, one sentence. Leave `position` unset so the text sits in the lower block and the pan stays clear in the upper half.
- **8 PM, evening story** (`"slot": "evening"`, `"layout": "post"`, `"from_post": "<post id>"`): repurposes that day's feed post. Reels become an 8-second clip with "New reel" pills; carousels and statics become a card of slide 1 with "Swipe through it on our profile". Optional `headline` overrides the post title.
- Stories are plain images or clips. The Graph API can't add link, poll or music stickers, so the call to action is the handle (`@tawaanapk`) or tawaana.com in the frame.

## Growth mode: second daily "fun" post (since 31 Dec 2026)
Jibran (31 Dec 2026): "one job: make my socials grow asap with diverse and interesting content", using memes and fun content on all channels, mixing Higgsfield with the original shoot, in every format (statics, videos, carousels).
- **Two feed posts a day.** The evening post (about 19:30–19:45) keeps the weekday mix above. A second **fun post at 13:30 PKT** is added every day, in its own brief `briefs/<YYYY>-W<ww>-fun.json` (week id `<YYYY>-W<ww>-fun`, `"time": "13:30"`, pillar `meme`). It is built from a branch that is NOT `week/**` (e.g. `fun/<YYYY>-W<ww>`), or with the build workflow's `brief` input.
- **Fun slot mix per 10 days:** about 5–6 Reels, 2 statics, 2 carousels. At least 4 of the Reels are re-cuts of the REAL Haifa shoot with meme text (POV, "Ammi vs me", "Me showing my tawa to every guest", courier/parcel, rishta aunty, late-night kitchen), and 1–2 are Higgsfield AI Reels built on the real product (challenge or ASMR style, hands only).
- **Raw shoot clips** (Mac ~/Downloads/"tawana - Haifa shoot"/video 1-6/raw data, 4K, shot vertical and stored rotated): cut with `ffmpeg -vf transpose=2,scale=1080:1920,fps=25`, 3–4 s per scene, 2–4 scenes per Reel. Store under `assets/fun/<week>/`. Stills (video 7, DSC*) need EXIF rotation.
- **Never use clips C3096–C3106 (boxes printed with another brand's name)**, or any frame showing packaging that is not Tawaana's.
- **Sound:** raw shoot audio has crew noise, so meme Reels mute the clip (`"mute": true`) and use the original Higgsfield music bed `assets/fun/2027-W01/music-tabla.mp3` (`"audio"`, `"audio_volume"` 0.35–0.55). Frying/sizzle clips keep their own sound under the music. Never use copyrighted or trending audio files.
- **Fun formats that work:** POV lines, Ammi vs me, rishta aunty, courier "baji parcel", rate-my-roti (Higgsfield food shapes on the real tawa), starter pack carousels on real stills, flip/no-stick challenges, "Tag the friend who…". The joke always lands on the product, in Roman Urdu plus easy English, and ends with a question or tag ask to drive comments and shares.
- All the hard rules still apply: no prices or sales, no "Jahez", no "cast iron"/"heavy", no AI faces, Haifa's real face is fine, never alter it, never let a model draw the pan in stills.
- TikTok (Buffer) and YouTube Shorts (PostZen) pick up every Reel in the queue, fun Reels included.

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

## Higgsfield credit budget (since 24 Dec 2026)

Jibran (24 Dec 2026): about **3,000 credits a month** are for organic content; plan weekly and never overspend on one Reel.
- **Weekly cap: 650 credits** per 7 days of content (a 14-day batch may use up to 1,300). Check `balance` before each batch; if it is under 1,000, make one Reel a week and say so in the PR.
- **Reels are required:** every week gets **2 Reels** (Mon tawa hero + Thu or Sun fry pan / hot plate), rotating the three pans. A batch with no Reels is incomplete.
- **Per Reel: one Seedance 2.5 generation (12 s, 720p, 84 credits). Hard cap 150 credits per Reel.** If a shot drifts, fix only that shot once (4–5 s, ~30 credits). If it still fails, use the two good shots and a composite still as the third scene; never regenerate a whole Reel twice.
- Stills: about 2–4 credits each; reuse approved plates and food cut-outs where they fit instead of generating new ones.
- No 1080p, no 15 s+, no `count` > 1 and no variants for organic Reels. Bigger pieces (brand film, ad sets) need Jibran's yes on a concept first.
- Log the credits used in the batch PR description.

## Premium look, never "AI-looking" (since 20 Dec 2026)

Jibran (20 Dec 2026): every new post must look premium and elite, not AI. Treat this as a gate: a frame that fails any check below is regenerated or dropped, never posted.

**Art direction**
- Editorial, quiet luxury: think a high-end cookware brand's lookbook, not a stock-photo ad. One hero (the real pan), generous negative space, at most 3–4 props, all at the edges.
- Palette: charcoal, walnut, cream/linen, matte black, brushed brass, with the copper text accent. Muted, warm, slightly desaturated. No neon, no oversaturated reds/greens, no HDR glow, no heavy vignettes.
- Light: one soft natural source (window light from one side, or warm evening lamp). Real shadows that fall the same way as the pan's shadow. No rim-light halos, no studio "everything lit" look.
- Texture over polish: linen weave, wood grain, stone pores, flour dust, a few crumbs, a drip of ghee, light steam. Slight phone/film grain. Nothing glossy, plastic or perfectly symmetrical.
- Surfaces: rotate between the approved plates (matte black hob with brass burner, black/green-black marble, walnut table, beige stone, linen breakfast table, zellige wall). Never the same surface on more than 2 posts in a row.
- Food: real home-cooked proportions, natural char and browning, sparse garnish. Food never larger than the pan.

**AI tells to reject (check every frame at full size)**
- Warped or melted cutlery, props that merge into each other, duplicated props, impossible reflections or steam.
- Plastic-looking or overly uniform food, perfect circles, repeated identical pieces.
- Any generated text, letters, logos or labels in the plate (jars, packets, newspapers).
- Hands with wrong finger counts or rubbery skin; any face.
- Mismatched perspective (plate not truly overhead), lighting direction that disagrees with the pan's shadow, cut-out halos around the pan or food.
- Over-smooth "airbrushed" surfaces with no grain.

**Typography and layout**
- Only the brand fonts and the renderer's layouts. Short copy: kicker, two-line headline, one sentence at most. Never fill the frame with text.
- Memes stay premium too: a clean typographic punchline on an editorial photo, in our fonts, not Impact-font templates, sticker clutter, emoji spam or screenshot collages.

**Plate prompt add-on** (append to every background-plate prompt): "editorial food magazine photograph, muted warm tones, soft single-source natural light, real textures and slight film grain, minimal props, nothing glossy or CGI, no text anywhere."

**Self-review before merging a batch:** put every composite on a contact sheet and ask: would this sit on a premium cookware brand's Instagram next to real photography? If not, redo it.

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

## Banned wedding wording (since 29 Dec 2026)
Never write the word for dowry (J-a-h-e-z, also "jahaiz") anywhere: captions, slide text, hashtags, alt text, Reel text, stories, blogs, file names or post ids. Also avoid Dowry, Bari, Dulhan/Bridal Set and Rukhsati Set. The 3-piece set is the **Shaadi Gift Set**; say "wedding cookware" or "a shaadi gift" instead.

## Real shoot with our model (since 31 Dec 2026)
Jibran: use the new real shoot "with different variation", AI + content made from the real content.
- **Source:** ~/Downloads/"tawana - Haifa shoot" on Jibran's Mac (raw 4K clips, VO takes, stills in video 7: DSC00238-00259). Finished edits: ~/Downloads/"Tawaana Haifa Videos"/final (6 Reels, approved 29 Dec) and final_magic (6 Reels M1-M6).
- **Faces:** Haifa's face is allowed (and wanted) in REAL footage and real stills. Never alter her face or body. AI-made people and faces stay banned.
- **Offers in the edits:** Reels 02 (Tawa No Maintenance, "free COD, order yours today") and 03 (Finally Found, "deals for two", "10% off") are STORIES ONLY. Feed/Reels/TikTok/YouTube use only the clean edits: 01, 04, 05, 06, M1-M6.
- **Mix going forward:** at least half of each week's Reels come from the real shoot (re-cuts, new hooks, b-roll + real stills), the rest AI Reels built on real product photos. Real stills (DSC*) can be used as slide backgrounds with text overlay.
- **Not Tawaana:** "model house raw data" zips and C2697-007.MP4 in Downloads are another brand's shoot. Never use them.
- 2027-W02 (11-24 Jan) is the first batch from this shoot: 10 Reels + 4 still posts; 02 and 03 run as midday stories on 14 and 21 Jan.
