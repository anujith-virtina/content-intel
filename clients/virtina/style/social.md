# Social — Virtina (LinkedIn + Instagram)

Every Virtina blog post becomes one **social pack**: a LinkedIn caption, an Instagram caption, and one
square poster image both platforms share. The copywriter writes a JSON pack.
`social/social_pipeline.py` renders the image, gates the copy, and posts it. Limits below are enforced by
the `qa` command, so a pack that breaks them cannot be published.

The format copies Virtina's existing feed (reference: instagram.com/virtinapro, post "Your Customers Are
Leaving. Do You Know Why?", Oct 2026). Match it. Do not invent a different format.

## Source of truth

Write only from `clients/virtina/output/social/_source/{wp_post_id}.json` (the fetched article).

- Every figure, percentage, and dollar amount must appear in the article. QA rejects any that do not.
- Never add a claim, example, client name, or statistic the article does not contain.
- Do not quote more than 15 consecutive words from the article. Rephrase.

## Caption (same structure on both platforms)

This is the house pattern. Keep the order and the emoji markers exactly:

```
🚨 {hook question or blunt statement, one line}

{one or two short sentences that set up the problem}

Here are {N} {things} {that ...}:

1️⃣ {Point name}
{One sentence, 20 words or fewer.}

2️⃣ {Point name}
{One sentence.}

... (3 to 5 points, matching the cards on the image)

💡 {The good news / the takeaway, one or two sentences}

👉 Read the full article {to learn / for ...}:
{canonical_url}
```

- Emoji: Instagram only, and only 🚨, 1️⃣ to 5️⃣, 💡 and 👉, each used as shown. No other emoji.
- **LinkedIn keeps only the 1️⃣ to 5️⃣ number markers** (user, 2026-10-15: "in linkedin try to avoid
  unnecessary emojis", and their own edits to the live LinkedIn posts removed 🚨, 💡 and 👉 but kept the
  numbers). So on LinkedIn the hook, takeaway and read lines have no marker. QA rejects any other emoji in
  `linkedin.post`.
- The article URL goes in the caption body, on its own line, on both platforms.
- No em dashes, no exclamation marks, no semicolons.
- Second person, active voice, contractions fine. Sentences of 20 words or fewer.
- No hype or filler words (full banned list in `clients/virtina/social.json`), no "vendor", no "reach out".
- Never promotional: no "our guide", "check out our", "read our". Never name a competitor agency.

**Voice: tell the reader their own problem, simply** (user, 2026-10-15: "when a user sees the post they should
feel like it's telling their problem.. without too technical, tell simply"). Write for the store owner, not a
developer. Open with the situation they live through (sales that don't match the traffic, a shopper giving up
at the last step). Explain each point from the shopper's side: what they feel, what goes wrong, what changes.
No settings paths, plugin names, acronyms or setup steps in captions. Those stay in the article. End with a
question that makes the reader check their own store.

LinkedIn goes deeper than Instagram (user, 2026-10-15: the first version "seems short of words"). Aim for
300 to 380 words: a 2 to 3 sentence setup with the article's key figure, then each point gets 2 to 3
sentences in plain words (the shopper's experience, what goes wrong, what changes when fixed).
Instagram stays short, one sentence per point.
LinkedIn: 1,500 to 2,200 characters including hashtags, first line 210 or fewer, 3 to 8 hashtags.
Instagram: 2,200 characters or fewer, first line 125 or fewer, 5 to 10 hashtags.
The two captions may be near-identical. Vary the hook line and the hashtag mix.
Hashtags: lowercase, letters and digits only, in the `hashtags` array, not typed into the caption.

## Images (1080 x 1080)

Slide 1 is always type `poster`. A carousel adds 2 to 6 `point` slides after it (`headline` 44 chars,
`body` 170 chars, `alt` unique per slide), one per numbered caption point. Use a single poster by default
and a carousel when each point needs a full sentence. Text on images is plain text: no emoji, no URL.

| Field | What it is | Limit |
|---|---|---|
| `headline_top` | white line above the main headline; sets up the tension | 34 chars |
| `headline_main` | big yellow line; the punch | 26 chars |
| `sub` | one white line under the headline, e.g. "5 checks to run before Black Friday" | 58 chars |
| `cards` | 3 to 5 callout cards, same points and order as the caption's numbered list | |
| `cards[].label` | card title | 20 chars |
| `cards[].detail` | card subtitle | 34 chars |
| `alt` | describes the image for screen readers | 20 to 120 chars |

- `headline_top` + `headline_main` read as one thought. Reference: "Your Customers Are Leaving." /
  "Do You Know Why?"
- Headlines are Title Case on the image (this is the one place Title Case is used). Cards are sentence case.
- If the renderer reports "text does not fit", shorten the text. Never ask for a smaller font.

## Pack file

Save to `clients/virtina/output/social/{slug}-{YYYY-MM-DD}.json`.

```json
{
  "client": "virtina",
  "slug": "ecommerce-ux-problems",
  "date": "2026-10-07",
  "wp_post_id": 43123,
  "canonical_url": "https://virtina.com/ecommerce-ux-problems/",
  "title": "Ecommerce UX Problems That Drive Customers Away",
  "approved": false,
  "linkedin": {
    "post": "🚨 Getting traffic but not enough sales?\n\n...\n\n👉 Read the full article to learn what could be hurting your store:\nhttps://virtina.com/ecommerce-ux-problems/",
    "hashtags": ["ecommerce", "ecommerceux", "conversionrate"]
  },
  "instagram": {
    "caption": "🚨 ...",
    "hashtags": ["ecommerce", "ecommerceux", "uxdesign", "webdesign", "ecommercetips"]
  },
  "slides": [
    {
      "type": "poster",
      "headline_top": "Your Customers Are Leaving.",
      "headline_main": "Do You Know Why?",
      "sub": "5 ecommerce UX problems that quietly cost you sales",
      "cards": [
        {"label": "Search", "detail": "No results"},
        {"label": "Product page", "detail": "Missing details"}
      ],
      "alt": "..."
    }
  ]
}
```

`slug`, `wp_post_id`, `canonical_url`, and `title` are copied exactly from the source file.
Never write a `state` key, the pipeline owns it.

## What the rendered poster is, and is not

The renderer draws the brand frame: blue background, white and yellow headline, numbered callout cards,
the Virtina logo and www.virtina.com. It cannot draw the illustrated scene (person, screens, props) that
Virtina's hand-made posts have. If a scene image is supplied at
`clients/virtina/output/social/slides/{pack name}/scene.png`, the renderer places it behind the cards.

## Publishing rules

- A pack is only posted once its article is live. While the WordPress post is a draft the pack is held.
- `auto_approve` is `true`: once the article is live and QA passes, the pack is posted with no approval step.
- Each channel is posted at most once per pack. The result is recorded in the pack's `state`.


## LinkedIn style update (user, 2026-11-02, supersedes the caption pattern and length above for LinkedIn)

- **No link in the post body.** Put the article URL in the pack field `linkedin.first_comment` and post it as the
  first comment from the Virtina page (links in the body are bad LinkedIn practice). QA accepts the URL there.
  Instagram keeps the URL line.
- **Write a LinkedIn post, not an essay.** One short line per paragraph, white space, a two-line gut-punch hook,
  specific and conversational, 100 to 250 words (600 to 2,200 characters). No "Here are the five things to
  check" scaffolding and no setup paragraphs.
- **Captions must add new value, never repeat the slide text.** The slides carry the points. The caption brings a
  scene, 2 to 3 surprising facts from deeper in the article, a "try this today" test, and a closing question.
- The first version of the 43764 pack is kept as `order-emails-not-sending-2026-11-02.v1-posted.json`.


## Standing rules from the user (2026-11-05)

- **Every published Virtina blog gets a LinkedIn and an Instagram post, created and posted without being reminded.** This is the agent's job. Do it once the blog is live (a scheduled or draft blog is held and posted when it goes live).
- **Alternate the format by day:** one day a carousel, the next day a single image. Check the last posted pack's `slides` count and do the other kind. Record the kind in the pack so the next one alternates.
- **Content must be very, very attractive and creative. Avoid ordinary content.** No generic stat cards, no stock-photo posters, no repeat of last post's idea. Open with a sharp hook or a vivid, specific moment from the buyer's day, use a bold visual idea (expressive faces, a striking before/after, a surprising object), and give the reader something they did not know or can test today. If the first idea feels like something any agency would post, throw it away and find a stranger, sharper one.
- **No ChatSKU in Virtina social posts** (see the no-ChatSKU-in-Virtina rule).
- The image rules above still apply: ChatGPT-generated scenes, logo on every slide, every image checked at full size, the section's own content (no unrelated metaphors) for blog images; for social slides, faces and a strong visual idea are allowed.
