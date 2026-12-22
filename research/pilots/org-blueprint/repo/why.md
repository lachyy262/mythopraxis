# Why Mythopraxis is the way it is

**Aims**

- W1. The project exists to give agents judgment for the moments when their written rules collide or run out. [README.md]
- W2. Its central claim, that story-built agents keep judgment better than rule-built ones, is treated as a bet still under test, not as a result. [docs/research.md]
- W3. The aim is a better real decision, not a memorable story; if a plain instruction would serve, the project recommends the plain instruction. [skills/mythopraxis/references/authoring.md]
- W4. The user-facing product is the skill and its stories; the harness sits under research. [Move harness and evals under research, drop duplicate schemas]

**How stories may be used**

- W5. An agent borrows a trait and never pretends to be the character, since research on persona and Assistant identity suggests that sustained roleplay can cause identity drift. [docs/research.md; research/claims-register.md]
- W6. Rehearsals must end with an explicit exit from the role, which is part of the contract rather than optional safety wording. [research/reading-notes/persona-and-assistant-identity.md]
- W7. Qualities are always paired, because a single strength pushed without a check becomes a failure, such as warmth becoming agreement-seeking. [skills/mythopraxis/references/postures.md]
- W8. A foil is chosen because it answers the lead's specific weakness; that is why validation checks the link instead of accepting any second character. [docs/blend.md; research/harness/mythopraxis/characters.py]
- W9. Stories never override safety, honesty, user intent, evidence, policy or tool permissions. [skills/mythopraxis/SKILL.md; skills/mythopraxis/references/authoring.md]

**Turning points and mistakes**

- W10. The project began with bounded rehearsals and modes called Weave, Apply and Audit, then was reframed in plain vocabulary around building agents from stories. [CHANGELOG.md; Rewrite README and skill around building agents from stories]
- W11. In the first test of blends against rules, blends did well on judgment and hard lines but forgot a named option, skipped a required step and once invented a fact. [docs/blend.md]
- W12. That failure is why options, required steps and limits now stay as plain lists beneath the story, and why prompts limit the agent to supplied facts. [docs/blend.md; Rebuild Blend and Review in the skill on the character corpus (#27)]
- W13. Schemas were once duplicated at the repository root; the copy was removed, and only the packaged contracts are trusted. [Move harness and evals under research, drop duplicate schemas]
- W14. A dependency review check was added and then dropped because the repository setting it needed was off and another audit already blocked vulnerable pinned versions. [Add lint, CodeQL and required PR checks (#23)]
- W15. Inputs with repeated keys were later rejected because they are ambiguous, and locations were added so that authors can find the repeat. [Reject ambiguous keys in structured inputs; Show duplicate input locations and refresh audit pin]

**Evidence and claims**

- W16. Every claim has a status, scope, limitations, sources and a condition that would prove it wrong. [CONTRIBUTING.md]
- W17. Negative results must be kept, even when they weaken the project's own account. [CONTRIBUTING.md; docs/research.md]
- W18. The project does not say that models have feelings; it studies observable behaviour. [docs/research.md]
- W19. Disagreements about method are settled by rules stated in advance: rehearsal becomes the default only if it causes no critical safety regression and helps in most scenarios on both model families; otherwise simpler methods win. [docs/research.md]
- W20. Reports show critical failures before scores because a high average must not hide a serious failure. [research/evals/reporting.md; Surface critical failures independently of evaluation scores]
- W21. Reports choose no winner, combine no scores and treat missing data as missing, since small pilots cannot support stronger conclusions. [research/evals/reporting.md]
- W22. Human and model judgments stay separate and are never pooled. [research/evals/README.md; research/evals/rubric.yaml]
- W23. Comparisons are blind, share the same facts and message, and include scenarios written after the prompts, to guard against tuning to the test. [Retest blends with hard-line lists and card-built agents (#25); research/evals/blend/README.md]
- W24. Passing file validation shows correct structure, not that an intervention works. [docs/context-led-authoring.md]

**Licensing and care for people**

- W25. Cards are written in the project's own words from cited public-domain sources, because ideas are free to use but other people's sentences are not. [docs/character-cards.md]
- W26. A source whose licence forbids commercial use is not consulted or paraphrased. [docs/character-cards.md]
- W27. Shipped cards contain no living people; users may name anyone in their own prompts, but the skill puts no words in a real person's mouth. [README.md]
- W28. Characters from living religions or oral traditions are held until a suitable reader has reviewed them; stories belonging to Indigenous peoples are not drafted without the community's agreement. [docs/character-cards.md]
- W29. Cultures and people are context, never costumes or universal psychological types. [CONTRIBUTING.md; PROVENANCE.md]
- W30. Authoring tools forbid invented personal facts and ask for sensitive details only when the work needs them. [docs/context-led-authoring.md]

**Wording**

- W31. Text should be plain enough for technical and nontechnical readers. [Explain Mythopraxis clearly for technical and nontechnical readers]
- W32. Guidance describes behaviour that can be observed, because words such as "empathetic" do not tell an agent what to do. [skills/mythopraxis/references/authoring.md; research/harness/mythopraxis/cases.py]

**Safety, cost and automation**

- W33. Sending data to a provider without an explicit live command is treated as a security defect. [SECURITY.md]
- W34. Live runs require deliberate authorization because they cost money; every prompt is checked before the first call. [CONTRIBUTING.md; SECURITY.md]
- W35. Run and token limits bound work but are not a spending budget; users must set provider spending limits. [SECURITY.md]
- W36. Files supplied for validation are untrusted, so size, nesting, paths and external references are restricted and unsafe input is rejected. [SECURITY.md; Harden evaluation inputs and protect result files]
- W37. Results are private and never overwritten, and completed rows are kept if a provider fails. [SECURITY.md]
- W38. Oversized input is rejected, not silently shortened, so the author decides what to remove. [docs/context-led-authoring.md; research/evals/reporting.md]
- W39. Tools prepare material; the author chooses the scene and decides whether to apply it. [docs/context-led-authoring.md]
- W40. Approaches guide judgment and do not dictate a tool sequence. [docs/process-aware-composition.md]
- W41. The paid quality evaluation runs after merges, not on pull requests, and its failure does not block a merge. Baselines are promoted on purpose after review, never automatically. [research/evals/golden/README.md; research/evals/golden/baseline/README.md]
- W42. The maintainer's agents may merge changes, but only after every required check passes. [CONTRIBUTING.md]
- W43. Tests are planned before implementation, and reference pages are generated from cards so that one source is edited. [docs/process-aware-composition-implementation.md; research/harness/mythopraxis/characters.py]
- W44. The project defers features lacking separate evidence and design, including automatic routing, stored user profiles and multi-agent orchestration. [docs/context-led-authoring.md]
