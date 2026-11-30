# Social: ElderCareMatters (Facebook + Instagram)

Drafted 2026-11-17. Status: DRAFT RULES, awaiting the user's approval of the first posts. The channels are the ElderCareMatters.com Facebook page and its linked Instagram account, posted through Meta Business Suite (business id 639127556833761, page asset id 920709664638966). Meta requires two-factor authentication for this business before the composer opens. The user must complete that step in their own Facebook security settings. Never change security settings and never type a code or password.

## Who we write for

An adult child under stress, often reading on a phone late at night, making a care decision for a parent for the first time. They are scared and short of time. The post must make them feel understood and give them one clear, useful thing, not a sales pitch.

## Voice and fences (these override everything else)

- Calm, warm, practical, plain words. Second person: "your parent", "your family". No emoji. No exclamation marks. No em dashes. No semicolons.
- This is health-related (YMYL) content. Never give medical advice. Never give legal or tax advice. Never state a cost or a statistic without the figure being in the linked article with a dated source. Never promise eligibility or coverage ("Medicare will pay"). Use "may", "usually", "check with" and name the authority (Medicare.gov, a licensed elder law attorney, the agency, the doctor).
- Never name a care provider or agency as recommended. Never imply ElderCareMatters is a medical or legal professional.
- No scare tactics, no guilt, no "you must", no countdowns.
- Write from the linked article only. Every figure and rule must be in the article. No more than 15 consecutive words copied.
- Banned words are those in `voice.md` (for example delve, leverage, navigate as a verb).

## Caption pattern (Facebook and Instagram)

1. First line: a real moment the reader recognises, in plain words, or a question they have typed into Google. 125 characters or fewer.
2. Two or three short lines that give one clear answer or distinction. Short sentences. One idea.
3. A short "ask this" list of two or three questions the reader can use on a phone call, when the article has them.
4. One calm closing question that invites the reader to share their situation, or points to the full article.
5. Facebook: the article link on its own line. Instagram: "Link in bio" is not available for us here, so put the article URL on its own line as the 8th line; keep it short. 
6. 3 to 5 hashtags, CamelCase, in the `hashtags` array: ElderCare, FamilyCaregivers, SeniorCare plus at most two topical ones.

Length: Facebook 60 to 150 words. Instagram 40 to 110 words.

## Images (1080 x 1080 square, or a carousel of up to 5)

- Realistic, warm, dignified photographs of real families and carers in everyday home or community settings. Natural daylight, soft warm tones. No clinical imagery (no wheelchairs, scrubs, stethoscopes, medical equipment, hospital rooms). No stock-looking posed smiling-at-camera shots. Faces are natural and unposed.
- Each image shows its own post's moment: for example an adult daughter reading a letter beside her mother, a son checking a phone call list at a kitchen table. No abstract art.
- On-image text is optional: a short headline in warm serif or sans-serif on a calm area, maximum 8 words, and the ElderCareMatters logo (`https://eldercarematters.com/wp-content/uploads/2026/11/ecm-logo.png`) bottom corner. Spell every word exactly and read it back.
- Alternate carousel and single image. Never repeat the previous post's template, hook or scene. Rotate the visual treatment.
- Quality floor: sharp, no waxy skin, no warped hands or faces, checked at 100%. Instagram: turn the AI label on for AI-generated images.

## Process

1. Source file `output/social/_source/{post_id}.json` from the live post.
2. Copywriter writes `output/social/{slug}-{YYYY-MM-DD}.json` (and a plain preview), reviewed against the fences above.
3. Show the first posts to the user. Until the user approves the style, do not post.
4. After approval and once Meta two-factor is done, post through the Meta Business Suite composer in the user's signed-in Chrome, record the URLs in the pack, and give the user the links.
