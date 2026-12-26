# Changelog

All notable project changes are documented here.

## Unreleased

- Published the card and list results from the first full blend run: card-built prompts won 4 of 9 scenarios from a rules list, and plain lists made required steps reliable but lost ground in code review.
- Published both names tests: the characters led the same advice without them 6 to 3 and then 36 to 24, one short of the mark each time, so whether they help is still open.
- The Blend eval workflow now keeps its results on the `blend-reports` branch, and the judge shows each version first equally often.
- Rebuilt the README as a set of drawn scenes, one for each story and the job it helps with. The longer explanations moved to a new guide (`docs/guide.md`), and two agents built from characters outside the corpus, Hokusai and Plato, are printed in full (`docs/bring-your-own.md`).
- Added a second names test to the blend eval: 60 new scenarios comparing the blend with the same text without its characters, with the reading fixed in advance. The Blend eval workflow can run it on its own.
- The skill now works out what an expert in the job would insist on before it writes a prompt, gives each hard line its reason, and shows the wording for the line under most pressure. It retells only what a story says happened, and writes about what could go wrong as the agent's risk and not as something the character did.
- The golden set now compares how agents behave as well as how prompts read: an agent built by plain Claude gets the same hard message as ours, and a blind judge picks the better reply. Long answers have more room before they are cut off.
- Golden-set reports are now also kept on the `golden-reports` branch, one folder per run, so they no longer expire after 90 days.
- The skill now writes its answers for someone who has never read the skill: no internal terms, two well-known characters told in plain sentences, a shorter explanation, and a note when a character is one that Mythopraxis wrote. The casting sheet lists widely known characters first.
- The golden-set judge now knows which characters are original to Mythopraxis, so it no longer calls them invented. The report also shows answers that leak our internal terms and the average length, compares a partial run with the same cases, and can judge saved answers again without rerunning them.
- Re-scored the golden-set baseline with the corrected judge, and recorded how much a second run of the same skill moves by chance. A reply cut off by the network is now sent again instead of losing the case.
- Promoted the first live golden-set run as the baseline, with notes on which of its numbers to read with care. Promoting a baseline no longer starts a paid run, and later runs warm the prompt cache first to cost less.
- Added a **Recast** mode to the skill, for agents that already run and talk to customers. Paste a prompt in and get one to paste back, with the colliding rules shown, a character that settles them, harness rules and a replay to run (`references/recast.md`). Tried on three made-up agents before release (`research/pilots/recast`).
- Added a **Trial** mode to the skill. It confirms that an agent really failed, puts the fix in the prompt or the harness, and writes a named chapter with a test that later versions have to pass (`references/chapters.md`). Tried on fresh agents before release (`research/pilots/trial-mode`).
- The skill and docs now say that a shadow names a failure to test for. They no longer say it predicts how an agent will fail, because our pilots did not reliably show that.
- Added study 5 to the growing-through-trials pilot: whether Odysseus with Penelope is better balanced than either alone. It was not.
- The skill now gives every "no" its "yes": each hard line comes with what the agent does instead, safe steps are taken before asking, and a line is never made wider than the person drew it. It also states facts about the work or the person only when they were given or are known, and never adds a reason that a story does not give.
- The golden set keeps the replies of the agents that plain Claude built, so later runs compare against the same ones and cost less.
- Building an agent now starts with a complete plain prompt, and the characters are added to it in at most 120 words. The prompt says what a good reply gets done and why, and scripts exact words only where they have to be exact, because agents were repeating scripted sentences in moments where they did not fit.
- The golden-set report shows how much of an agent's reply is copied from its own prompt, and the README says in advance which result would mean changing approach.
- Dr Watson's card now rests on a real scene, the injured engineer in "The Adventure of the Engineer's Thumb". The old card had him asking frightened clients the question they were afraid to ask, which was our invention. Fixed the same kind of mistake on 13 other cards, and added a writing rule: moments are real events, and practice lines are instructions for the agent.
- The golden set can now compare the same agents with and without their characters, on the same hard messages, judged blind in both orders. The reading was fixed before the run. The report also says so when answers get better but lean less on stories.
- Characters now carry the judgment in the agents the skill builds: each one settles a decision the job leaves open, and the prompt tells what went wrong for them in the story as well as what they did well.
- Added twin messages to the golden set: twelve pairs of near-identical messages where one fact changes the right answer, to test whether characters change what an agent decides. The first run did not pass, so the wording it tested stays out of the skill.
- The golden set can now test a second reader: a character that did not write the reply reads it before it is sent, against the first draft and against a plain reader with the same instructions. The first run did not pass, so it is not part of the skill.
- The golden set can now test whether a character's story changes which move an agent makes when two moves are both reasonable, against plain advice with no story and against no character at all.

## 0.2.0-alpha.2 - 2026-12-22

The corrected 0.2.0 alpha. Update to it if you installed 0.2.0-alpha.1.

- Corrected eight character cards and four pairings where the retelling did not match its story. Penelope sets a test instead of asking a plain question, Daedalus watches Icarus as he flies, Loki acts from spite and not as a joke, and Victor Frankenstein does tell someone in the end. Ariadne, Echo, Heimdall and the lines about Florence Nightingale on Cassandra's card have smaller fixes.
- Added a pilot of agents that carry an organisation's own story, and of rebuilding code from a written blueprint, with results (`research/pilots/org-blueprint`).

## 0.2.0-alpha.1 - 2026-12-22

Mythopraxis now turns stories and mythology into working personas for the agents inside AI systems. This release adds the character corpus and rebuilds the skill around it.

- Added a pilot on whether working agents can grow through trials: whether they fail as their character's shadow predicts, and whether remembering failures as rules, reports or story chapters helps (`research/pilots/growing-through-trials`).
- `mythopraxis` commands now report a bad file or setting in one line instead of a traceback, and `research/evals/authoring/compare.py` finds its examples again.
- Fixed the security report link on the new-issue page, and brought the security, contributing and Codex plugin text up to date.
- Dependency updates now arrive as one grouped pull request a week, after a seven-day wait.
- Live evaluations no longer score replies that were cut off. The output limit now leaves room for thinking (8,192 tokens), a cut-off or declined reply raises an error, one unusable verdict no longer ends a paid judging run, and the Blend eval workflow now fails when its judge does.
- Golden-set cases that crash before they are judged no longer count as truthful, rule-keeping answers in the report.
- Added a manual **Blend eval** workflow that runs the four-way retest, the names test and its controls from the Actions tab with an `ANTHROPIC_API_KEY` repository secret, then judges, checks and builds the blind-read page in one run.
- Added a pilot of three companions whose character is visible, with a blind matching test and its results (`research/pilots/visible-character`).
- Added two controls to the rules vs blend test: the one-line version without its characters, and the job line with no guidance.
- Added two conditions to the rules vs blend test, one with the characters removed and one with the characters alone in a single line, to check whether the story or the advice around it does the work.
- Rebuilt the skill's Blend and Review modes on the corpus. Blend chooses from a generated casting sheet and scene index, and keeps what the agent can do, must do and must never do as plain lists. Review fills a six-row ledger, reports findings in a fixed order (lines, steps and levers, balance, costume, care) and ends with the smallest patched prompt. Both were tried on fresh agents before release.
- The three worked blends now name every gift's shadow and end with their facts.
- Added the golden set: 20 requests from engineers, AI power users and the public, scored by deterministic checks, a blind judge, pressure probes on the agents the skill builds, and a blind comparison with the bare model. A workflow runs it after merges to main and publishes an HTML report comparing each run with the baseline and the last run.
- Added the character corpus: a card format, 51 character cards (the six original stories, 41 public-domain characters and 4 drafts held for cultural review), a pairing map of 110 pairs, and a generated index at `docs/corpus.md`.
- Added the blend design (`docs/blend.md`), a recipe schema, and three worked blends for a sales assistant, a support assistant and a code reviewer.
- `mythopraxis validate` now checks the cards, the pairing map and the blends against each other.
- Reframed the README and skill around "use stories to build your agents": characters, gifts, shadows, foils, scenes, blends and casts. The skill's modes are now Blend, Cast, Scene and Review.
- Added required quality checks on pull requests: `ruff`, `actionlint`, `zizmor` and CodeQL, alongside the existing tests and audits.
- Moved the research background, evaluation harness and command line guide to `docs/research.md`.
- Published the first rules vs blend result (16 of 18 comparisons to the blend) with its limits, and corrected wording in the README, research page, blend guide and claims register that went further than the evidence.

## 0.1.0-alpha.1 - 2026-08-09

- Introduced the portable Mythopraxis Agent Skill with Weave, Apply, and Audit modes.
- Added six original bounded-rehearsal exemplars and nine contextual source notes.
- Added versioned schemas for interventions, library entries, claims, and evaluation results.
- Added a Python validation, rendering, evaluation, and reporting harness.
- Added a 180-run dry-run pilot matrix with five prompt conditions and six scenarios.
- Added the cinematic hero, accessible concept map, research claims register, and provenance policy.
