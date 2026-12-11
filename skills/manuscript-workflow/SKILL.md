---
name: manuscript-workflow
description: How to edit, condense and deliver the constant-pH manuscript (Overleaf git repo) - who decides, push rules per Overleaf repo, length limits, main text vs SI, paper story. Use for any request that mentions the manuscript, paper, abstract, figures for the paper, SI, or an Overleaf repo, and before briefing a manuscript or literature agent.
---

# Manuscript workflow (constant-pH)

KB facts: dec-paper-story, dec-manuscript-overleaf-push, dec-validate-rex-vs-long-ti, dec-run-names.

## Push rules (resolved 2026-12-10 from two memory notes)
- constant-pH manuscript repo (git.overleaf.com/6ad7df11d72db1d3c7f7e939, clone
  `/share/crsp/lab/chenl72/yuanmis1/constant_pH/manuscript/overleaf`): `git pull`, edit, compile, commit,
  `git push`. No visual page check needed (user 2026-10-20 17:10 "once done editing just push, no need for
  visual check, I will do it"). Never force-push.
- Every other Overleaf repo (e.g. ML-MD-Peptide/DL_for_Peptide/manu/67dcb31562d318224738b64b): `git pull`
  only, never push (user 2026-10-13 "you can git pull but you can never push"). Edit and compile locally
  (Tectonic, batch job), then write a .md that lists exactly what to change/upload on Overleaf.
- Resolution: the older general "no push" note and the newer "integrate + push" note do not conflict.
  The constant-pH repo is the explicit exception (newest, most specific instruction); no-push stays the
  default for all other repos.

## Writing order: top-level points first (user 2026-12-11)
- Any paper, section or rewrite starts as top-level points agreed with the user in chat: one line per point,
  in the order of the argument (for example intro: problem -> what makes it possible -> what this work adds ->
  what is tested and why). No prose before the user has agreed the points.
- Then expand slowly, one point at a time: point -> 2-4 sentences -> paragraph. Show each step; the user
  corrects the points, not finished prose.
- Language at every step: plain and concise, suitable for a scientific publication (register: skill
  user-communication). No filler, no claims beyond the data.
- "Do not ask" below applies after the points are agreed: then write and deliver without further questions.

## Deliver, do not draft
- A request "in the manuscript" ends in `manuscript/overleaf/sections` + compile + commit + push.
  Drafts in `manuscript/drafts/` alone do not count (user 2026-10-28 "have manuscript and literature agents
  been slacking off?").
- Brief manuscript agents to integrate and push; after each finishes, check `git log` in the overleaf repo.

## Do not ask
- I write the paper (user 2026-11-03 "no, you are writing paper ffs"). Once a story or result is agreed,
  update title, abstract, sections, caveats and figures and push without asking.
- Ask only about new compute (e.g. long TI runs).

## Length and shape
- Readable JCTC-style paper (user 2026-11-03 "no one will read it if it's 59 pages").
- Main text <= ~6,500 words, <= 7 figures; abstract <= 200 words; SI <= 25 pages. Report main and SI page
  counts separately.
- Current stage (user 2026-11-03): figure-driven draft. Outline, then one section per figure (full caption +
  2-4 bullets with numbers), < 3,000 words excluding SI. Intro, methods and other prose stay commented out.
- Never grow by accretion: when adding a result, replace or condense existing text; do not append.

## Story (KB dec-paper-story)
- Goal: a method that combines λ-dynamics with a QM Hamiltonian for constant pH.
- Main text: method; pH-REX validated against the longest same-Hamiltonian TI; chemically relevant design
  choices (exchange period, ladder gap and replica count, bias, counterion, two sites).
- SI: FP32 counterion, Blackwell speed, cost/compute accounting. p2 refit is secondary (transferability).
- Setup-estimator framing: no SM14 numbers as priors or as validation of transfer (KB dec-model-setup-estimator-inputs).

## Text rules
- ASD-STE100 register and reply rules: skill user-communication. Run names: KB dec-run-names.
- Figures follow skill project-plotting (PMF = manuscript Fig 1 layout, manuscript/scripts/keyfigs.py).
