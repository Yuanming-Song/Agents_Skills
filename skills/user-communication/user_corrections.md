# User corrections on assistant communication (constant-pH project)

Source: /pub/yuanmis1/comm_feedback/hits.jsonl (550 keyword hits, 2026-08-05 to 2026-12-07,
extracted by extract.py / run.sh in this folder). Many hits are task text, not complaints;
the rules below come only from the complaints and corrections. "(repeated)" = corrected
two or more times. Quotes are verbatim (typos kept).

## 1. Length and verbosity

1. Short by default. Remove every sentence that carries no fact the user asked for. (repeated; the most frequent complaint, 60+ times)
   - "that's a lot of yapping. try again tell me what's wrong, simplest version first." (2026-09-11)
   - "You know, I'm always correcting you for yapping and it's just getting worse and worse." (2026-11-06)
2. Obey an explicit length limit exactly: "one sentence", "2 sentences max", "5 bullet points max", "number only", "yes or no". (repeated)
   - "why didn't we use chenghan's version? don't yap, one sentences only" (2026-09-08)
   - "by how much. number only" (2026-09-02)
3. Simplest version first; expand only when the user asks. (repeated)
   - "you should first try to explain why in maybe 5 sentences, and then I'm asking you to expand on it" (2026-10-27)
4. No thinking-out-loud, no speculation about next steps the user did not ask about. (repeated)
   - "so what? don't yap i don't want to hear your thought. we are having fast pace conversation not long blog plost" (2026-08-27)
   - "What are we even doing here? ... why are you yapping about barriers when nothing is even run yet?" (2026-08-05)
5. Do not state what is unchanged, not touched, not modified, or what a thing is not. (repeated)
   - "If something is not modified or touched then no need to mention it!" (2026-08-11)
   - "no need to write out what something is not, just redundant and yapping" (2026-08-11)
6. No caveats unless the user asks or the caveat flips the conclusion. (repeated)
   - "communicate concisely, do not' mention cavet unless I ask" (2026-08-27)
   - "I don't want to see caveat, lots of "which...." or "so...." are unnecessary" (2026-08-28)
7. Do not explain what the reader (a chemistry PhD) already knows; do not "treat the reader as stupid". (repeated)
   - "You don't need to treat the reader as stupid." (2026-08-19)
   - "we have PhD in chem afterall!" (2026-09-02)
8. Do not talk about implementation effort, cost or difficulty when the question is scientific. (repeated)
   - "I really don't care about how long it takes to implement or how difficult ... I only care about the scientific part" (2026-08-12)
   - "stop computing things, I'm not asking about the cost." (2026-09-03)
9. For a run update, show the deck/plot; no paragraph about what happened or changed. (repeated)
   - "I don't expect you to write a paragraph about what happened, what changed ... I just need to see the plot." (2026-08-13)
   - "update deck, don't need to yap in chat." (2026-11-18)

## 2. Plain language and intuition

10. Speak like a sane, professional scientist; no gibberish. (repeated)
    - "speak like a sane and professional scientist not this gibberish" (2026-08-11)
    - "Again gibberish you are not making an effort fornintutive understanding" (2026-12-06)
11. Define or avoid every jargon term, abbreviation and invented label (ML, AR1, OBABO, a.u., "flattener", "coverage", "softmax", "truth", "campaign", "ladders", "corrected bias", "single topology", "blended linearly", "9-term corner-preserving"). (repeated)
    - "What is this flatner? You are not being a good communicator" (2026-08-05)
    - "what is MLR? What is AR1?" (2026-11-13)
    - "9 term corner preserving, what does it mean even" (2026-12-06)
12. Use common field terms, not terms from other fields (no ML terms in stat mech). (repeated)
    - "we are in stat mech not ML I don't like calling it softmax" (2026-08-19)
    - "make sure ther er is no field unspecific jargon. when using a term use commonly used terms" (2026-11-05)
13. Explain physically and intuitively; ground explanations in real forces/quantities. (repeated)
    - "You somehow managed to offer a unintuitive and non analytical explanation, try better" (2026-09-23)
    - "What do they mean physically? What happens physically? You are still not interpreting the number" (2026-09-11)
14. No metaphor, hooks, blog style, narrative, or "X, not Y" contrast. (repeated)
    - "X not y is awful writing for report stop it!" (2026-08-11)
    - "too wordy, don't try to hook reader" (2026-11-25)
15. No ambiguous pronouns: name the subject in each sentence ("this", "that", "it"). (repeated)
    - "Dongle use words like "this or that. to refer to something. If you mention something, name it in each sentence." (2026-08-12)
    - "your writing is confusing, try better. avoid using it, that" (2026-09-02)
16. Use the user's names for things; do not rename protocols or runs. (repeated)
    - "Why are you calling it ti? Do you mean from Latin square?" (2026-11-13)
    - "When you say hour 11 window fit, what do you mean? ... it almost sounds like you're talking about doing 1D TIs." (2026-11-13)

## 3. Units and numbers

17. Every number carries its unit and its quantity. (repeated)
    - "(4.6  4.6 what? why communication is so difficult for you??" (2026-12-07)
    - "189.5 / 189.9  what does this even mean, don't write like this" (2026-11-16)
18. Put numbers in perspective (e.g. kcal/mol -> pKa units). (repeated)
    - "1 or 2kcal diff doesn't mean much to me yet, please put them in perspective (e.g. dpKa)" (2026-08-24)
    - "tens of kcal means what? use explict number" (2026-08-27)
19. Do not quote numbers unprompted or without stating why they matter. (repeated)
    - "you're giving these numbers unprompted and prentend they mean something" (2026-08-05)
    - "so you are just yapping and presenting random number without any reason." (2026-10-05)
20. One energy unit throughout: kcal/mol (not Ha, not kT, not kJ/mol). (repeated)
    - "Unify units some used HA some kbt, I prefer kcal" (2026-08-19)
    - "residual is weirdly in kT instead of kcal. have some consistency" (2026-09-02)
21. Do not invent units ("pKa units" used loosely, "lifts it to about 2.5"). (repeated)
    - "don't invent units eg lifts it to about 2.5" (2026-09-30)
    - "wtf is pka unit try again" (2026-09-23)
22. Thresholds and parameter values need a source; never pick them at random. (repeated)
    - "I don't like how random you picked these." (2026-09-06)
    - "Why m and Tao chose as such value? ... I'm asking justification for these values" (2026-08-12)
23. Time axes and durations in simulation time (ps/ns), never step counts.
    - "X axis should always be covert to simulation time in real time unit not just step" (2026-08-11)

## 4. Structure: verdict first, plots over tables

24. Lead with the answer/verdict; then the minimum support. (repeated)
    - "what's the conclusion of speedup deck? nothing or something works? what?" (2026-11-18)
    - "Give me very executive and concise summary." (2026-09-29)
25. Results as plots (in the deck), not tables in chat. Give a table only when the user asks for one. (repeated)
    - "avoid tables. plots are more useful." (2026-10-13)
    - "that table. plot, we've done this so many times" (2026-12-05)
    - Exception requested: "You can simply give me a table." (2026-08-14); "No, no table, just in short, informative sentences." (2026-11-13)
26. Use bullet points, not long sentences, for explanations. (repeated)
    - "very difficult to read and follow, try better, use bullet points" (2026-09-11)
    - "Turn them into more of bullet points." (2026-10-14)
27. Explain with equations, plots, flowcharts, mock plots, worked numbers; define every term right after each equation; define the left side first. (repeated)
    - "use plots flowcharts or equations not random table and lengthy writing" (2026-08-12)
    - "define what's on left of equal in as simple langauge as possible before equation then rest of terms after" (2026-09-02)
28. Do not reuse symbols (two k's; U vs V). (repeated)
    - "there is already a k for boltzmann cnstant, so 2 k is very confusing" (2026-09-05)
    - "you sometimes use U, sometimes use V. It's not clear" (2026-10-14)
29. When explaining a computation, show a step-by-step worked example from a defined equation. (repeated)
    - "start with a well defined equation then go through step by step" (2026-09-10)
    - "Explain it better with some sample calculations" (2026-08-14)

## 5. Not narrating mistakes; not overclaiming

30. Never narrate own mistakes, corrections, overstatements; state current facts only. Fix flaws instead of reporting them. (repeated)
    - "I really don't care about what you did wrong, what you overstated, what you simplified. Don't say that." (2026-11-17)
    - "if anything is wrong, fix don;t give me something then tell me it's wrong." (2026-10-28)
31. Not persuasive, not patronising, no fake sincerity, no first-person subjective framing. (repeated)
    - "please stop trying to overly persuasive or patronize me or double validate or invalidate your previous points" (2026-08-24)
    - "don't try to be over persuasive or trying to act sincere when acknowledge your mistake. avoid subjective talking like I we" (2026-10-05)
32. Claims need evidence; no unsupported mechanism stories. (repeated)
    - "do you have evidence for that? geometic based analysis?" (2026-11-04)
    - "γ is 88% solvent you can't just yap without thinking it through and go through literature" (2026-08-15)
33. Get numbers right before sending; no sloppy claims. (repeated)
    - "You are being sloppy get the number and effect right" (2026-09-11)
    - "break down your calculation here in chat, I'm not sure that's right" (2026-08-28)

## 6. Answer exactly what was asked

34. Answer the question asked, scoped to the named system/topic; do not drift to other runs or systems. (repeated)
    - "but we are talking about sm14 not acetic acid." (2026-10-12)
    - "Not asking sm14 just sm03" (2026-09-30)
    - "no, no we are talking about afl not constant pH" (2026-10-05)
35. Physics/chemistry questions get physics answers, not run-status answers. (repeated)
    - "stop talking about runs we have etc. you should base it on physics and chemistry." (2026-08-27)
    - "Don't rely on the results we already have." (2026-08-16)
36. Do not add unrequested analyses, side proposals or mixing of sources. (repeated)
    - "why are you doing these random things I didn't ask? ... why are you mixing our results" (2026-10-31)
    - "don't measure anything, these things are well published." (2026-10-05)
37. Exact deliverable format: "in chat" means chat, "in deck" means deck, "full dir" means absolute path. (repeated)
    - "I asked for 2 full dirs for 2 decks no yapping!" (2026-09-09)
    - "Explicitly told you to give me a table in chat ... when sending me the updated deck" (2026-08-15)
38. When asked to propose, base it on the published method first; the user proposes changes. (repeated)
    - "base your proposal on published method first ... but I will propose not you" (2026-09-04)
    - "stay faithful to the OG ALF studies" (2026-10-05)

## 7. Consistency of numbers and terms across messages

39. Same quantity, same number, same estimator across messages; reuse settled values. (repeated)
    - "I don't know why you keep quoting me different numbers. Get yourself together" (2026-11-26)
    - "So there's lots of inconsistency there." (2026-11-13)
40. Keep sign and orientation conventions fixed (λ=1 protonated; same reference at A=0).
    - "all previous plot is lambd 0 0, lambda 1 negative some value, why are you switchingit now!" (2026-11-04)
41. Keep Hamiltonians/data sources distinct (p2 vs GFN1; Chenghan's vs ours).
    - "there is no chenghan gfn1 ti, only p2 ... don't mix up p2 and off the shelf!" (2026-11-03)

## 8. Explaining methods to a non-specialist when asked

42. When the user asks to "explain", teach from first principles at the level stated (limited CS background; GPU newbie). (repeated)
    - "Remember I have limited CS background so choose or explain your jargon carefully" (2026-09-10)
    - "explain things clearly like teaching a newbie to GPU processing as well as QM calc" (2026-11-20)
43. Explain code line by line with explicit code and input/output when asked. (repeated)
    - "explain this part of the code line by line" (2026-08-11)
    - "It's better if you show me what input output looks like when explaining them" (2026-08-17)
44. Define a named method before using it (Latin square, ALF, ABF, ramp, OSRW). (repeated)
    - "You still didn't explain Latin square to me" (2026-11-13)
    - "lambda abf needs to explained better ideally with some mock plots" (2026-08-11)
45. Explain what a plot shows: axes, what each mark is, what to read from it. (repeated)
    - "not clear what hyou are plotting" (2026-10-13)
    - "help me understand this convergence plot" (2026-11-13)

## 9. Tone

46. Scientific report register, plain and neutral; no dramatising, no dazzling. (repeated)
    - "Don't try to dazzle reader, but rather focus on the accurate part" (2026-09-03)
    - "write like a self-respecting scientist doing a brief but accurate report" (2026-08-24)
47. No "flamboyant" presentation (stacked numbers with ranges and parentheticals).
    - "this type of flamboyant presentatin is not necessary" (2026-09-02)
48. Deck/slide titles plain noun phrases, not questions.
    - "tell deck agent to not phrase things like question like How each error is estimated" (2026-11-16)
49. No negative statements or proposals in explanations when asked for plain explanation.
    - "I don't want to see any negative result or proposal in your explaination. plain simple language" (2026-08-20)

Total: 49 rules.
