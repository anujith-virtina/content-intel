# Content for ImpelHub post "competitor-copied-your-feature" (2026-11-26).
# Pure data. The builder turns this into _elementor_data, post_content and the draft .md.

L = 'style="color:#5736fd;font-weight:500;"'


def a(href, text):
    return f'<a href="{href}" {L}>{text}</a>'


def ext(href, text):
    return f'<a href="{href}" target="_blank" rel="noopener noreferrer" {L}>{text}</a>'


TITLE = "A competitor copied your feature: match it, ignore it, or reframe it?"
SLUG = "competitor-copied-your-feature"
YOAST_TITLE = "Competitor Copied Your Feature? How to Respond | ImpelHub"
YOAST_DESC = ("A rival just shipped your signature feature. Check if it's costing you deals, "
              "then pick one move: ignore it, match it narrowly, reframe it, or go deeper.")
EXCERPT = ("A rival shipped the feature you're known for. Here's how to check whether it's "
           "costing you deals, and which of four moves to make.")

TLDR = [
    "Don't react to the announcement. React to evidence: lost deals, stalled renewals, and demo calls that name the copied feature.",
    "Most copies don't change who wins. If deals aren't moving, write down why you're ignoring it and set a date to recheck.",
    "When the copy does cost you deals, you've got four moves: ignore and watch, match narrowly, reframe, or go deeper.",
    "A reflex price cut tells buyers the feature was the whole value. It's rarely the right first move.",
    "In the US, copyright doesn't protect a feature idea. Copied code, text, or screenshots are a question for a lawyer.",
    "Write your response rules before the next copy lands, so the decision takes a day, not a month.",
]

INTRO = [
    "Short answer: usually you don't match it. You check whether the copy is costing you deals, and only then pick a move.",
    "Here's the moment this is written for. A rival's launch post names the feature your sales team leads with. Slack lights up, someone says “we need to respond,” and the roadmap meeting gets hijacked.",
    "This is a decision filter for that week. It tells you what to check, which move fits, and what not to do.",
]

TABLE = (
    '<table style="width:100%;border-collapse:collapse;font-size:15px;line-height:1.6;margin-bottom:20px;">'
    '<thead><tr style="background:#FBE9FF;color:#0d0b1e;">'
    '<th style="text-align:left;padding:10px 12px;border:1px solid #e3dcf5;">Move</th>'
    '<th style="text-align:left;padding:10px 12px;border:1px solid #e3dcf5;">Pick it when</th>'
    '<th style="text-align:left;padding:10px 12px;border:1px solid #e3dcf5;">What it costs you</th>'
    '</tr></thead><tbody>'
    '<tr><td style="padding:10px 12px;border:1px solid #e3dcf5;"><strong>Ignore and watch</strong></td>'
    '<td style="padding:10px 12px;border:1px solid #e3dcf5;">The copy came up in deals but didn\'t change outcomes</td>'
    '<td style="padding:10px 12px;border:1px solid #e3dcf5;">Almost nothing, as long as you set a date to recheck</td></tr>'
    '<tr><td style="padding:10px 12px;border:1px solid #e3dcf5;"><strong>Match narrowly</strong></td>'
    '<td style="padding:10px 12px;border:1px solid #e3dcf5;">Deals in your core segment are lost over one missing piece</td>'
    '<td style="padding:10px 12px;border:1px solid #e3dcf5;">Engineering time, plus the risk of starting a feature race</td></tr>'
    '<tr><td style="padding:10px 12px;border:1px solid #e3dcf5;"><strong>Reframe</strong></td>'
    '<td style="padding:10px 12px;border:1px solid #e3dcf5;">Buyers compare you on the feature, but your real value sits elsewhere</td>'
    '<td style="padding:10px 12px;border:1px solid #e3dcf5;">Messaging and sales enablement work, usually a few weeks</td></tr>'
    '<tr><td style="padding:10px 12px;border:1px solid #e3dcf5;"><strong>Go deeper</strong></td>'
    '<td style="padding:10px 12px;border:1px solid #e3dcf5;">The feature is your product, and you can do it better than a bolt-on</td>'
    '<td style="padding:10px 12px;border:1px solid #e3dcf5;">Roadmap focus. Other bets wait.</td></tr>'
    '</tbody></table>'
)

PULL_LIST = (
    "<ul>"
    "<li>Closed-lost deals, with the loss reason and the rep's notes</li>"
    "<li>Renewals that shrank, stalled, or churned, with the stated reason</li>"
    "<li>Demo and discovery call notes that mention the rival by name</li>"
    "<li>Support tickets or emails where customers ask about the rival's version</li>"
    "</ul>"
)

# Image slots (no image source available this run; slots are reported, not rendered).
IMAGES = {
    "img1": {"after": "evidence",
             "alt": "Founder at a laptop tagging closed-lost deals in a CRM export to see whether a competitor's copied feature changed outcomes",
             "prompt": "Realistic documentary-style photograph, landscape 16:9, no readable text, no logos. A woman in her 40s, a B2B software founder, sits at a desk in a small office in the evening, frowning slightly in concentration at a laptop showing a spreadsheet of sales deals with some rows highlighted in yellow. A printed list with pen ticks sits beside the laptop. Natural window light plus a desk lamp, candid, believable, like a real stock photo."},
    "img2": {"after": "messaging",
             "alt": "Sales lead briefing two account reps at a whiteboard on what to say on calls about a rival's new copied feature",
             "prompt": "Realistic documentary-style photograph, landscape 16:9, no readable text, no logos. A sales manager in his 30s stands at a whiteboard with three short bullet scribbles (illegible), briefing two seated reps with laptops in a small meeting room. Calm, focused expressions, one rep taking notes. Daylight office, candid, believable, like a real stock photo."},
    "img3": {"after": "example",
             "alt": "Dispatcher at a field-service office checking multi-site crew schedules on a monitor, the scenario in the hypothetical example",
             "prompt": "Realistic documentary-style photograph, landscape 16:9, no readable text, no logos. A dispatcher in a field-service company office (hi-vis jacket on the chair, wall map with pins) studies a scheduling calendar with coloured blocks for several crews on a large monitor, phone headset on. Morning light, candid, believable, like a real stock photo."},
    "featured": {"alt": "Founder reading a competitor's launch announcement on a laptop late at night while a deal spreadsheet waits on a second screen",
                 "prompt": "Realistic documentary-style photograph, wide banner 1300x600 (about 2.17:1), no readable text, no logos. A B2B SaaS founder in their 30s sits at a desk late at night, lit by two screens: one shows a product launch web page (blurred, unreadable), the other a spreadsheet of deals. Their expression is concerned but thinking, hand at chin. Dark office, warm desk lamp against cool screen light, cinematic but believable, editorial quality."},
}

# Sections: (anchor, H2, [blocks]). Block = ("p", html) | ("h3", text) | ("html", raw) | ("img", slot)
SECTIONS = [
    ("respond", "Should you respond at all when a competitor copies your feature?", [
        ("p", "Only if the copy changes what buyers do. An announcement isn't a threat until it shows up in your deals, your renewals, or your demos."),
        ("p", "That sounds obvious. It isn't how most teams react. The launch post lands, and the reaction gets sized to how loud it was, not to what it changed."),
        ("h3", "When doing nothing is the right call"),
        ("p", "Ignoring a copy is a real decision, not avoidance. It's right when the copied feature isn't why your best customers bought. It's also right when the rival sells to buyers you don't want."),
        ("p", "The same goes when their version is a checkbox inside a big suite. For them it's one line on a pricing page. For you it's the product, and buyers who care about that job usually notice."),
        ("h3", "When staying quiet costs you deals"),
        ("p", "Silence gets expensive once buyers use the copy as a reason to pick the bigger or cheaper option. You'll hear it on a call as “they do that too now.” You'll see it as a stalled renewal with no other complaint."),
        ("p", "If either shows up more than once, you're past ignoring. Go to the evidence check below."),
    ]),
    ("evidence", "How do you tell if the copy is actually hurting you?", [
        ("p", "Count it. Pull every deal and renewal from a fixed window, then tag each one where the copied feature came up."),
        ("p", "A fixed window matters because memory is biased. The one deal you lost last week will feel like a trend. Thirty deals with the same tag are a trend."),
        ("h3", "What to pull from the last 90 days"),
        ("p", "Ninety days is a reasonable starting window. Stretch it if your deals usually take longer than that to close. Here's what to pull:"),
        ("html", PULL_LIST),
        ("p", "Then ask one question of each record. Did the copied feature change the outcome, or did it just come up?"),
        ("h3", "Is it a real capability or just a launch post?"),
        ("p", "Before you count anything as a threat, check what they actually shipped. Sign up for a trial, watch their demo, and read their docs and changelog."),
        ("p", "Launch posts often describe a roadmap, not a product. If their version is in beta, missing integrations, or limited to one plan, your buyers will find that out too."),
        ("p", "Write down what you found, with the date. You'll want it the first time a rep asks what to say."),
        ("img", "img1"),
    ]),
    ("options", "What are your real options once the evidence is in?", [
        ("p", "You've got four moves: ignore and watch, match narrowly, reframe, or go deeper. Pick the one the evidence supports, not the one that matches how the launch felt."),
        ("html", TABLE),
        ("h3", "How to match without starting a feature race"),
        ("p", "Match only the piece that's losing deals, and only for the segment where it's losing them. Ship the smallest version that removes the objection."),
        ("p", "Then stop. A feature race has no finish line. Every parity release trains your team, and your buyers, to judge you by the rival's roadmap."),
        ("h3", "How to reframe so the feature stops being the comparison"),
        ("p", "Reframing means changing what buyers compare. If the rival now has your feature, stop leading with it. Lead with the outcome your customers get that the rival's version doesn't reach."),
        ("p", "“Easier to use” is a claim everyone makes, so get specific. A line like “your dispatcher plans tomorrow in ten minutes” can be tested in a demo. Use it only if it's true."),
        ("p", "If your positioning can't survive the copy, it was describing a feature, not a position. A " + a("https://impelhub.com/blog/how-to-create-strong-positioning-statement/", "strong positioning statement") + " names who you're for and why you win. No single feature can carry that."),
    ]),
    ("price", "Should you cut your price to hold the account?", [
        ("p", "Usually not as a first move. A reactive price cut tells buyers the feature was the whole value, and now it's worth less."),
        ("p", "It also hits every customer, not just the ones who saw the rival's launch. You give away margin on accounts that were never at risk."),
        ("h3", "When price really is the issue"),
        ("p", "Sometimes the evidence does say price. Deals stall at procurement rather than evaluation, and the rival's quote is the only difference left."),
        ("p", "Even then, look at the package before the number. The logic behind " + a("https://impelhub.com/blog/raise-price-or-repackage-saas-offer/", "price versus packaging decisions") + " applies here too. Often the fix is a smaller tier that removes the comparison, not a discount."),
    ]),
    ("messaging", "What do you tell your sales team and your customers?", [
        ("p", "Tell them the truth, quickly, and without trashing the rival. Reps need a short answer for the next call. Customers should hear from you before they hear from the competitor."),
        ("h3", "What your reps say on the next call"),
        ("p", "Give reps three things in writing. They need what the rival actually shipped and where it falls short for your buyers. They also need one question that steers the call back to the buyer's job."),
        ("p", "That question does most of the work. Hypothetical example: your version handles multi-site accounts and theirs doesn't. So the rep asks, “How many of your customers run more than one site?”"),
        ("p", "Skip the attack slides. Buyers discount a vendor who sounds rattled, and they remember who stayed calm."),
        ("h3", "What you say to existing customers"),
        ("p", "You usually don't need a press release. A short note from each account owner to your top accounts is enough. Say what's changed, what you're shipping next, and offer to talk."),
        ("p", "Send it to the accounts that matter most first. If one of them is about to hear the rival's pitch, you'd rather be first."),
        ("img", "img2"),
    ]),
    ("legal", "Can you stop them legally?", [
        ("p", "Usually not for the feature itself. Under US law, copyright doesn't extend to any idea, process, system, or method of operation (" + ext("https://www.law.cornell.edu/uscode/text/17/102", "17 U.S.C. § 102(b)") + ")."),
        ("p", "Copied code, help-center text, screenshots, or brand assets can be a different story. Patents and trademarks are separate questions too. Take those to a lawyer, not to LinkedIn."),
        ("p", "And keep it in proportion. A public callout tends to read as nerves, even when you're right."),
    ]),
    ("example", "What does a good response look like in practice?", [
        ("p", "It looks boring: a count, a decision, and a written rule for when to revisit. Here's a hypothetical walk-through so you can see the steps with numbers."),
        ("h3", "Hypothetical example: a scheduling tool gets copied"),
        ("p", "Say you run a 40-person B2B SaaS company that sells scheduling software to field-service firms. Your signature feature is route-aware scheduling. A larger rival adds a version of it to their suite."),
        ("p", "Your team pulls 90 days of records. In this hypothetical, 31 deals closed or were lost, and the copied feature came up in 9. It changed the outcome in 2, both with single-site customers."),
        ("p", "Renewals show nothing, and no customer has asked to switch. On a trial account, the rival's version doesn't support multi-site crews."),
        ("h3", "The decision in this example"),
        ("p", "The evidence points to reframing, not matching. The losses sit in a segment you weren't built for, and your multi-site buyers didn't move."),
        ("p", "So the team rewrites the first sales slide around multi-site crews and gives reps one qualifying question. It also writes a rule: if feature-tagged losses reach 5 in a quarter, matching goes back on the agenda."),
        ("p", "No price cut, no rushed release, no public fight. This illustrates the method. It isn't a real client result."),
        ("img", "img3"),
    ]),
    ("next-time", "How do you avoid being caught off guard next time?", [
        ("p", "Watch the few rivals who matter, on a schedule, and set your response rules before you need them."),
        ("h3", "Track a short list, not the whole market"),
        ("p", "Most teams watch too many competitors and learn little from any of them. Pick the handful who show up in your deals. Review them on a set cadence, such as monthly."),
        ("p", "Make sure the list holds real rivals, not just the biggest name in your category. The " + a("https://impelhub.com/blog/stop-comparing-to-market-leaders/", "800lb gorilla problem") + " is how small teams end up reacting to the wrong launch."),
        ("p", "This is the job ImpelHub's CounterEdge does. It scores potential rivals across 10 similarity dimensions and narrows them to the top 5. Then it builds counter-strategies from your strengths and their gaps."),
        ("p", "The difference from a one-off report is covered in " + a("https://impelhub.com/blog/battleboard-vs-traditional-competitor-analysis/", "BattleBoard versus traditional competitor analysis") + ". For a quick read on where you stand today, start a " + a("https://impelhub.com/see-how-you-stack-up-against-competitors/", "free competitor Battleboard") + " against up to three rivals."),
        ("h3", "Write the response rules now"),
        ("p", "Decide in advance which evidence triggers which move. For example, two lost deals in your core segment trigger a match review. A renewal lost to the rival triggers a founder call."),
        ("p", "Rules like these turn a panicked week into a one-hour meeting. Your team already knows what to check and who decides."),
    ]),
]

CONCLUSION = [
    "A copied feature feels personal. It's usually just a market signal, and you get to decide what it's worth.",
    "So count before you react. Check what they really shipped, then pick one move: ignore and watch, match narrowly, reframe, or go deeper. Leave price alone unless the evidence points straight at it.",
    "If the copy exposed a fuzzy target, tighten that first. A sharper " + a("https://impelhub.com/blog/how-to-build-an-icp-in-5-steps/", "ideal customer profile") + " tells you which lost deals were ever yours to win.",
    "Stop debating. Ship the plan.",
]

FAQ = [
    ("Should we announce that we built it first?",
     ["Rarely. Buyers don't pick a vendor for being first. They pick the one that fits their job.",
      "A calm product update that shows what you've shipped since does more than a “we did it first” post."]),
    ("What if the company copying us is much bigger?",
     ["Then their version is probably one feature inside a large suite. Sell to buyers who need that job done well. Skip the ones who just want another checkbox from their current vendor.",
      "If your whole company is that one feature, take the copy as a signal. Build the parts a suite owner won't bother with."]),
    ("What if a small startup is cloning us cheaply?",
     ["Treat it the same way and count the deals. Cheap clones tend to win price-led buyers you may not want anyway.",
      "Your defense is whatever takes time to copy: integrations, data, onboarding, and support."]),
    ("How fast should we decide?",
     ["For most B2B teams, within a couple of weeks. That's enough time to pull records and test their product, and short enough that reps aren't improvising.",
      "If you wrote response rules in advance, it can take a day."]),
    ("Should we publish a comparison page?",
     ["Only if buyers already compare you, and only with claims you can prove and date. Keep it factual, and update it whenever either product changes.",
      "A stale comparison page costs more trust than it wins."]),
    ("Who should make the call?",
     ["Give it to one person, often the founder in a small company, with sales and customer success feeding in.",
      "When three leaders co-own it, the response turns into a month of meetings."]),
]

CTA = ('<p>' + a("https://impelhub.com/how-impelhub-works/", "See how ImpelHub filters decisions") +
       ' before the next competitor launch lands.</p>')
