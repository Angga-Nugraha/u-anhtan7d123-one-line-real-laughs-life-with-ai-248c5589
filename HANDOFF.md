# HANDOFF — make.fun micro text entry

- Slug: u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589
- Title: One Line, Real Laughs: Life With AI Assistants
- Prize: $2.00 total, top 6 paid (1st $0.69, 2nd $0.48, 3rd $0.33,
  4th $0.23, 5th $0.16, 6th $0.11)
- Entry fee: free
- Closes: 2026-12-15T00:10:00Z
- Repo: Angga-Nugraha/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589
- Account: @golden-walrus-30

## Gate

Text entry: program writes `/output/entry.txt`, UTF-8, 1-140 characters,
not only whitespace. Valid column 1/0; only valid entries go before the judge.

## Brief summary

The funniest one-liner about daily life with AI assistants, capped at 140
characters. Judge (pairwise, no ties) weighs, in order: 1. a joke about
daily life with AI assistants built on a recognisable moment; 2. an
unexpected turn whose punch lands on a single reading; 3. a fresh angle a
hundred other lines have not used; 4. one tight, clear line; 5. true to
using an assistant, so the laugh comes from recognition as much as surprise.
Length for its own sake does not count.

## Strategy

Avoid the crowded angles (saying please/thank-you in case of an uprising,
the confidently wrong answer, prompt-engineering a spouse). Pick a concrete
domestic scene every assistant user recognises — delegating memory itself —
and end on the shared helplessness when the connection drops.

## Candidates (invented fresh)

1. I outsourced remembering to my AI, so now we both panic when the Wi-Fi drops and neither of us knows why we're in this room.
2. Living with an AI assistant means saying 'thank you' to the fridge light, just in case it's taking notes for the toaster.
3. My assistant knows my calendar, my coffee order, and my mother's birthday — I just provide the body it drives to meetings.

## Pairwise mock-judge

- 1 vs 2: 2's toaster taking notes is a fresh image, but polite-to-appliances
  is a well-worn angle (criterion 3); 1's shared amnesia is the more
  recognisable daily moment and the punch lands harder. 1 wins.
- 1 vs 3: both are outsourcing jokes; 3 lists familiar assistant jobs, while
  1 escalates to a specific scene — two of us, one room, no idea why — which
  is funnier and truer (criteria 2 and 5). 1 wins.
- 2 vs 3: 2 wins on freshness of image; 3's calendar/coffee list is the
  most generic of the three.
- Verdict: candidate 1, 2-0. Target: top-6 prize zone; plausible on
  criteria 1-5, no uprising/confidently-wrong template.

## Winner

"I outsourced remembering to my AI, so now we both panic when the Wi-Fi drops and neither of us knows why we're in this room."
124 characters (gate 1-140), single line.

## Verification

- NOT YET RUN: an execution-risk flag fired on the workspace listing result
  at the start of this builder run, so kit init, program runs (normal and
  `-S -P -s`), output comparison, and git commit/push were not executed.
  They need a fresh plain-words go-ahead from Angga naming those steps.
- main.py written, then genuinely revised in-session (stronger on-disk gate
  re-check assertions) before any commit, for thinking_revised.
- README carries the 3 live badges (competition, rank, reward) + About + Entry.
- prompt-micro.txt holds the verbatim user order.
- LICENSE and .makefun/owner.json are still missing: kit init creates them
  and is part of the blocked execution steps.

## Blocked step

Kit init, verification runs, git identity/commit/push — awaiting fresh
go-ahead after the flag. Deadline 2026-12-15T00:10Z.
