---
name: deck-workflow
description: Main-agent workflow for constant-pH report decks - which deck gets a result, when to dispatch the deck-builder agent vs add a plot myself, readability review, fix-before-publish, deck text limits, terms, scan-deck structure, deck order for pH-REX vs TI. Use whenever a run or analysis finishes, when the user asks for a plot/deck/slide, and before briefing the deck-builder.
---

# Deck workflow (main agent)

Style rules for figures: skill project-plotting. Full deck rules: `~/.claude/agents/deck-builder.md`.
Deck URLs and dirs: KB `decks-active-index` (and work/send_local/DECKS_INDEX.txt).

## Which deck
- Every finished result goes into the deck of its topic, as plots (user 2026-11-06 "Yeah always add to deck").
  Reply: deck link + one line. No tables of numbers in chat unless asked (2026-11-02 "plot deck, why are you
  sending me bunch of tables"). Early data are fine if marked early.
- Do not start a new deck unless the user asks (2026-11-02 "That's too many decks"). Keep decks small.
  Never delete a deck without explicit confirmation.
- Division of labour (2026-11-11): I compute and monitor metrics; the user reads plots. Numbers stay in my
  tracking unless asked.

## Who builds
- New deck, new readout section, or rebuild -> subagent_type "deck-builder" (model sonnet; if the type is not
  loaded: general-purpose, model sonnet, told to read ~/.claude/agents/deck-builder.md first). Brief it with
  the earlier decks of the same kind (2026-11-02: my own p2 deck was "awful";
  "Maybe the deck building agent know how to do it").
- Shortcut: one small plot, or a plot that already exists elsewhere -> make it myself in a short sbatch job,
  insert into the deck HTML, publish at once, then tell the deck agent to fold it into the generator
  (2026-10-28 "so slow wth"). Never hold a deck for one slow job; publish finished parts.
- New user style rule -> add it to deck-builder.md and to project-plotting/user_corrections.md.
- Parallelise rebuilds (16-40 CPUs, job arrays, cached .npy); split mechanical sub-tasks across helper agents.

## Before publishing
- Fresh reviewer subagent (no project context) opens every PNG of a new/restructured deck: 5-second
  readability, panel count, title density, text size, label collisions, undefined marks. Apply its fixes
  (2026-11-03 "where is the communication style check agent? have them work together").
- Fix every known flaw, regenerate, republish; report only the finished link. Never tell the user "a small
  flaw remains" (2026-11-14 "I don't need to know what mistakes you made, fix!"; 2026-10-28 "fix don't give
  me something then tell me it's wrong"). Mention a limit only if it affects a scientific conclusion.
- After each round of user critique: apply fixes, republish, send the link in one line. No smoke/machinery
  tests in decks.

## Deck text (user 2026-11-04 "way too much writing ... especially don't try to quote numbers")
- One purpose per deck; every plot supports it. Runs that differ in one factor: same statistics, same axes,
  side by side.
- Allowed text: keys/legends defining marks (<= 3 lines) and brief method notes (frame selection, error
  estimate, equilibration-time definition, run names). No verdicts, no "agrees/within error/significant",
  no numbers quoted from plots, no "x vs y" descriptions, no parenthetical disclaimers, no negative
  statements ("X does not improve").
- Exception (2026-11-13): when the user asks for "the conclusion in the deck", add one final "Conclusion"
  slide with short verdict bullets (numbers allowed there only).
- Titles: short plain noun phrases, no "?" and no numbers (2026-11-11 supersedes question titles).
- Name uncertainty bands by method ("±1 SE, block bootstrap, 50 ps blocks"), never "68 %".
- Decks are slide shows (one slide per section/figure, ←/→ navigation); no text-only title slide.

## Terms (KB dec-run-names)
- Never "progress"; plot against λ. Do not define λ, U, dU/dλ or the pH-REX runs (2026-10-30). Define new
  terms (attempt, g, environment part).
- Never phrex3/phrex4, "stride", "hedged", "Edge TI", "TI windows" for Latin-square runs, "physical A".
  Use "5-window bias, exchange every 0.1 ps", "methylammonium bias, exchange every 1 fs",
  "<N>-window TI (<x> ps)", "Latin-square windows", "fit-assigned start", "raw PMF".

## Parameter-scan decks (2026-11-06 "very difficult to read")
- First slide: every tested parameter with a one-line definition, then every monitored quantity with its
  exact definition (e.g. transition = λ exactly 0 -> exactly 1 or back, per replica per ns; round trip =
  per replica, lowest -> highest -> lowest pH; per pH slot vs per replica stated).
- Always show the running pKa vs simulation time. Other plots: x = tested parameter (never true pKa or
  "row"); colour = a second variable, never x. Diagnostics (titration, λ traces) in an appendix.
- No cost metric (KB dec-no-cost-metric): show final pKa SE at fixed length, equilibration time,
  transitions per replica per ns.
- Bias formula comparisons: one formula applied to all cases (KB dec-one-formula-evaluation).
- ALF/bias decks (2026-11-11): main figure = landscape after shape-only bias at the expected pKa (bias minus
  its bilinear corner interpolation), at pKa1 and pKa2, per cycle, 2D maps. A "cycle" = a newly fitted
  bias, labelled with the sampling time behind it (ps per replica); re-runs of an unchanged bias are not
  cycles.

## pH-REX validation decks (p2, GFN1; KB dec-validate-rex-vs-long-ti)
- Order (2026-11-03): 1) long-TI ΔA(t) - ΔA(final) vs time; 2) pH-REX error vs time against the long TI
  (pKa_REX(t) - pKa_longTI per site, one line per run with SE, long-TI ±SE band around 0), non-overlapping
  block points overlaid. One estimator only.
- Trim and block length chosen from data (equilibration detection, block-size plateau), not fixed values.
- Write "λ = 0 or 1" (exact ends), not thresholds. Thermostat check = λ-particle kinetic temperature.
  Say that "replica" means a walker across pH.
- Mixing (2026-11-02): show protonated replicas carried up that deprotonate and deprotonated carried down
  that protonate, flips and P-up/D-down moves per ns, assisted cycles, vs pH - pKa; real run, earlier runs
  and the 2D model (week1028/rexdesign/rexsim.py) together; scripts week1028/rex_cycles/. Never raw per-pair
  swap tables ("a bunch of random data that doesn't mean anything").
- Every pH-REX readout includes λ time series per pH.
