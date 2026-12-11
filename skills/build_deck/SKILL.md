---
name: build_deck
description: Build or revise a presentation deck for this user (research talks, group meetings, cross-group meetings, progress decks) as a Slides artifact. Use whenever the user asks for slides, a deck, a talk, or a change to an existing slide or plot in one. Holds the user's standing rules on story, layout, wording and plots, and the workflow that avoids overwriting their hand edits.
---

# build_deck

Rules and workflow learned from building the cross-group QM/MM pKa deck (Nov 2026, about 270 published
versions). Most of those versions were rework. The causes were always the same few: too much detail, too
many words, layouts published without looking at them, and the user's own edits overwritten. This skill
exists to avoid those.

Read the memory notes first (`deck-style-uci`, `user-affiliation`, `slides-*`, `hpc-deck-inbox`). Where a
note and this skill disagree, the newer instruction from the user wins.

## 1. Agree the story before making slides

- Ask who the audience is and what they already know, if the user has not said. Write for the least
  expert person in the room (in Nov 2026: first-year MD students who had not done QM).
- Give the story in chat as one line per slide and wait for the user's reaction. The user often says
  "in chat first" or "show me plot first"; then do not touch the deck until they agree.
- One thread from motivation to outlook. Each slide answers the question the previous one raised.
  A method or term appears on the slide where it is introduced, never earlier (no TI, QM/MM or
  λ-dynamics on the motivation slide).
- Big picture over detail. Not every run, test or number deserves a slide. If a detail makes the talk
  harder to follow, it stays out.
- When the user asks to add something to an existing slide, add it there. Do not make a new slide.
- Match the depth to the audience, not to what was done. Naming the QM method (r2SCAN-3c) is fine; the choice of
  basis functions for the bias, fit forms and similar internals matter to the work but overwhelm this audience
  (user, 2026-12-07). Do not mention every single thing.
- Do not run new analysis or simulations for a deck unless asked. Use plots and data that exist
  (HPC decks arrive in `~/hpc3_inbox/decks`).

## 2. Slide layout

- Text on the left, plot on the right. A scheme or flow chart may run left to right across the slide.
- Not every slide needs a text block. A short list of bullets from top to bottom is often enough.
- Use a flow chart when the point is a procedure or a contrast between two routes. Shared steps get one
  box in a neutral colour; only the part that differs is highlighted.
- White background. UCI Blue `#0064A4` titles and emphasis, dark blue `#1B3D6D` body, grey `#555759`
  captions, gold `#FFD200` for accent shapes only. No dark slides. `assets/deck_uci.css` is the
  stylesheet of the Nov 2026 deck and a good starting point.
- No label above the title ("What we tried · 2"). No row of three cards. Nothing overlapping.
- Body text never under 24px.
- Every slide opens with its title only. The first bullet comes on the first click, then one bullet per
  click; a figure arrives with the bullet it belongs to. `~/deck_src/tools/title_first.py` converts a slide.
- The footer holds short references only (author and year). Nothing else goes there.
- The cover shows the user's current group and department (see `user-affiliation`).
- Cover: short topic title; the name (English name followed by 宋元明) low on the slide; group, department and
  university each on its own line; month and year in the footer.
- White space is a defect: the user flagged "too much white space" on five slides on 2026-12-08. Fill the slide by
  enlarging the figure or widening the gaps evenly, and check the render. Do not fill it with more text.
- A slide with one bullet: figure centred, the bullet below it (user, 2026-12-08). Keep the text left-aligned
  with the title otherwise; never centre a text block.
- The legend sits next to the thing it explains, never between two figures where it could belong to either.
- A results slide shows the molecule again and gives the final values as numbers, so it stands without the
  earlier slide (user, 2026-12-08).

## 3. Wording

- Titles name the topic ("SM14: microstate and pKₐ"). No sentence titles with the result in them.
- Bullets are short phrases, not sentences. Cut every word the slide works without.
- Plain words. Define any term the audience may not know, once, where it first appears. Spell out an
  acronym once in the deck (FIRES).
- Write chemistry as a chemist would: R₂NH₂⁺, R₂NH, not "N–H cation".
- Never use the "x that y" sentence pattern, "Need / Obstacle / Idea" blocks, "Issue 1 / Issue 2"
  framing, or "At UCI: …". For a local group say "(think Mobley lab)".
- Do not use the word "estimator". Energies in kcal/mol.
- Do not explain what the audience knows or what the speaker will say aloud (for example λ = 1 is
  protonated, once it has been introduced).
- Leave out internal method names the user said to skip (p2-xTB in the Nov 2026 deck).
- Never write a bullet (or a bold number in text) for a value the reader can read off the plot. The user removed such bullets twice on 2026-12-07 ("−3.7 → −1.2", then "SM14 against the reference: −3.7"): "reader can read 3.7 from the plot, no need here". Before publishing, check every bullet against the figure and delete any that restates it.
- Bold sparingly: no bold labels, terms or definitions. The key value is marked once, in the figure itself.
- Property plots put the property (pKₐ) on the y axis and the sites or molecules on x.
- No error bars on slide plots: "only introduce more questions and confusions" (user, 2026-12-07). Keep the SEs in the plot script and give them in chat.
- One term per concept across the whole deck: "experiment" / "experimental", never "measured" or "exp" (user, 2026-12-07).
- A motivation plot must show a difference that survives the reference; errors of the same sign and size in every molecule cancel and justify nothing.
- Bullets are takeaways only. Cut hard: the user called bullets "dragging and wordy", numbers "random" and a
  restated plot a "pointless point readers can see" (2026-12-08). No number unless the talk needs it.
- A bullet belongs on the slide whose figure shows it. Do not mention a concept nothing on the slide shows, do
  not preview the next slide ("this is for next slide"), and do not use an idea before the talk reaches it
  (coupled sites were pitched on a slide where the runs were still one proton at a time).
- Captions: one short line or none. The user removed several as "too much detail".
- Name each method once and use that name on every later slide. When the user asks whether it generalises, give
  that as one bullet and tell them in chat if it is untested.
- Equations: show one only for a quantity the slide plots; define every symbol right beside the equation, not
  in a caption elsewhere ("N not defined"); plain coefficients (a, b, c), no prefactors that need explaining.
- Notation for this user: free energy is A, never G; no "2 kT"; no bare single-letter names for a new quantity
  (write A_res or "residual", not R).

## 4. Plots

- A plot must be understood at once. One point per plot. If it needs explaining, simplify it or pick
  another one.
- Prefer, in this order: a figure from the literature (cited in the footer), an existing plot from the
  user's HPC decks cropped to the key panel, a new plot from existing data. Draw a schematic only when
  none of these exists, and say that it is a drawing.
- If a paper's figure cannot be opened, say so and ask the user to grab it. Do not redraw it from memory.
- Panels that are compared share a y axis. Label axes in words with units. Put the legend where it does
  not cover data, with colours matching the slide text.
- Average or merge things that are equivalent (symmetric sites) instead of plotting them separately.
- Show the plot in chat (send the file) before putting it on a slide when the user asks for the plot first.
- Keep every plotting script in `~/deck_src/` so the figure can be regenerated.
- A curve from thermodynamic integration carries a dot at each λ window, so the audience sees it was sampled.
- When a literature figure sets the scale (a challenge's error distribution), mark the user's own result on it
  with a keyed marker, and tell the user in chat how comparable the two are (blind or retrospective, same reference or not).
- Order the x axis as the talk goes: the simple reference case first, then the test molecule's sites, then
  differences between them.
- After regenerating a plot, compare its values with the image it replaces and say whether anything but the
  layout changed. Update the image's alt text to the new values.

## 5. Stay true to sources

- Report literature numbers as the paper does, including its corrections (symmetry corrections were
  left out once and the user objected).
- Check each reference by DOI before it goes in a footer. doi2bib's lookup address returned 404 on 2026-12-08;
  `curl -sL -H "Accept: application/x-bibtex" https://doi.org/<doi>` gives the same BibTeX. PubMed's efetch gives
  abstracts when Crossref has none.
- A footer cites the work the slide actually shows: the paper a figure or number comes from, and each named
  method where it first appears (r2SCAN-3c, ABF, ALF, replica exchange, Latin hypercube). Drop a citation once
  its content has left the slide. Cite the audience's own code where it fits (Amber constant pH for an Amber group).
- Write a reference the same way on every slide ("Li, Zhang & Chan 2025", not "Li et al" on one of them), and
  keep the back-up reference slide in step with the footers.
- A value from a cheaper method (xTB) can sit far from experiment. If it goes on a slide, tell the user in chat
  and offer a short method label.
- Tell the user in chat about anything recalled from memory and not re-read. Do not put it on a slide as fact.
- Never present gas-phase or cluster results as if they were solution QM/MM, or one method's numbers
  under another's name. Know the method, system and run length behind every number, and give them in chat when asked.

## 6. Mechanics

**Start.** Call the artifact tool's guide or quickstart with intent `slides` and follow the Slides type's
own instructions. Read its format and viewer references before writing slide HTML. Use whichever
artifact tools the session offers; their names change between sessions.

**Working copy.** Keep it in `~/deck_src/<deck>/project/` (`deck.json`, `deck.css`, `slides/<id>.html`).
Never keep it only in the session scratchpad: the Nov 2026 working copy was lost that way.

**The user edits the deck by hand.** The published artifact is the source of truth, not the local copy.

1. Right before changing a slide, read that slide from the live artifact.
2. Apply the change to what was read, keeping every edit the user made.
3. Publish only the slides that changed. Never republish the whole deck in bulk.
4. If the publish reports a conflict or a newer version, re-read and merge. Never force.

**Look before publishing.** Render the slide and look at the image:

```
~/mlxtb/env/bin/python ~/.claude/skills/build_deck/scripts/preview.py ~/deck_src/<deck>/project <slide ids> [--sheet]
```

Output goes to `~/deck_preview/<id>.png`. Images a slide references as `/_blob/<id>` must be copied to
`~/deck_preview/_blob/<id>`; do this each time an image is uploaded. The script reports missing ones.
Check for: overlap, text running off the slide, type under 24px, half-empty slides, unreadable figures.

**Known viewer difference.** The Slides viewer drops `<sub>`, `<sup>` and `vertical-align`; the local
preview does not show this. Use Unicode (ₐ ₀ ₁ ₂ ² ⁺ ⁻) in text and render equations as images.

**No speaker notes.** Do not write speaker notes (`<aside>`): the user said "don't draft speaker notes for
me" (2026-12-06). Leave the `<aside>` empty on new slides and do not add to notes on existing ones.
Caveats, sources and extra numbers go to the user in chat.

**Comments.** For each comment: read the thread, re-read the live slide, make the change, publish, reply in the
thread with what changed, then resolve it. Leave a thread open only when it waits on the user's decision. A
second reply in an answered thread needs the first reply's id (`continues_reply_id`). When the user's message
arrives with a slide selected in the viewer, the comment is about that slide. Take a comment literally and do
only what it asks: "remove" means remove that element, "even lower" means move it further.

**Small edits.** For a one-line change use the artifact's in-place edit on that slide file, then make the same
change in the working copy. For anything larger, fetch the slide to disk, copy it over the working copy, edit,
render, publish. Copy only files fetched in that same step: older files in the scratch folder are stale and
overwrote newer local slides once (2026-12-08).

**Clicks.** After adding or removing a fragment, renumber so the indices stay contiguous, and say in the reply
which click each new element is on.

## 7. Working with the user

- Short answers. Lead with the result. No hypotheses, plans or option lists unless asked. The user has
  said "too yappy" many times; when unsure, cut the reply in half.
- Answer the question that was asked, in the terms it was asked (a question about trajectories is not
  answered with free energies).
- When the user says "fix then" to a list of open items, settle everything possible without asking again.
- Do not start simulations or long jobs for a deck without asking.
- For data on the cluster, draft a short message for the user to paste to the HPC agent, or message it
  directly when a channel exists. Ask for processed data and the plotting script together.
- "Last human input" means the user's edits are frozen: improve around them, do not replace them.

## 7b. Talk scripts (when the user asks what to say)

- Only in chat, never as slide notes.
- Write it as speech: vary sentence length and shape, use questions, pauses and pointing ("look at the grey bars").
  A script of same-shaped declarative sentences, one per line, was rejected as "very repetitive ... driving
  readers away" (user, 2026-12-07).
- Each slide's point must come across, but never announce it ("the takeaway is ...").
- No signposting: never "keep this in mind", "I will come back to this", "everything later builds on this",
  "remember the earlier run". The order of the slides must make the link by itself (user, 2026-12-07).
- A concept is used only after the slide that introduces it. pKa, constant pH and reference compounds were on the
  alchemical-proton slide before the pKa slide; the user had them moved after it.
- Do not read the slide out. Define each term once, where it first appears, and link each slide to the next.

## 8. Before saying a slide is done

- [ ] Read from the live artifact just before the edit; user edits kept
- [ ] Rendered and looked at; no overlap, type at least 24px
- [ ] Text left, plot right; title names the topic; bullets are short phrases
- [ ] Plot readable at once; compared panels share a y axis; units given
- [ ] Nothing on the slide that is introduced later in the talk
- [ ] Footer has references only, each checked
- [ ] No speaker notes written; caveats and unverified items told to the user in chat
- [ ] Only the changed slides were published
