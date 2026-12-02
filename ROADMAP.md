# ck: Product Roadmap

> Maintained by [claude-roadmap-skill](https://github.com/code-katz/claude-roadmap-skill). Last updated: 2026-12-01.

---

## Current Roadmap

## Current State Snapshot

**What works well:**
- The product pipeline (opportunity, market research, brief, PRD, team, roadmap, architecture, brand guide, design), drilled on real projects from 2026-10-01 to 2026-10-05.
- `/ck:plan`, `/ck:start` and `/ck:do`, used in d20mob and hireling since 0.1.10.
- `/ck:claude-md` (0.1.12) writes a project's "How we work" from ck's template and sorts its memory.
- The memory gate (0.1.13), asking in the message since 0.1.14: a proposal and an approval before any memory is saved.
- Current models since 0.1.15: Opus 5.5, Sonnet 5.5 and Haiku 5.5; Fable for judgment, on 5.2 since 0.1.32.
- A shorter `/ck:start` (0.1.16, about 1,080 words read per use instead of 2,699), with its chips back (0.1.17, confirmed in hireling).
- A shorter `/ck:do` (0.1.18, 1,082 words read per use instead of 3,344), with its git steps in `scripts/do.sh` and no cost guess.
- `/ck:cost` (0.1.19): what a session's work costs, in tokens and dollars.
- A team per project (0.1.20): a core of eight seats plus the invites and drops in `.claude/ck-team.conf`, and ck casts only from that team.
- Short listings (0.1.21): what ck adds to every session's listing drops from 2,549 words to 531, and one memory-gate run reads 603 words instead of 3,014.
- A pull request's own cost (0.1.23): the merge hook charges the sessions that worked on the branch, finds the right pull request (`cd`, `--repo`, a URL), prints one line in the session, and leaves the numbers on the pull request as data.
- Lane endings (0.1.24): a lane ends with its own finished sentence and leaves the next lane and the next command to the coordinator. d20mob and hireling carry the new "Finishing a session" sentence.
- The stage's model (0.1.25): How we work tells a stage session to check its own model before anything else, whoever wrote its brief, and to stop and wait for go when it is on another. Until then the stop came only from the brief, and coordinators that wrote their own briefs left it out.
- The drawing's link (0.1.26): How we work and Kai tell a session that every message showing or changing a drawing gives the page's link with the picture, as a clickable `file:///` link, without being asked. Until then a drawing lane could send only pictures.
- The model and effort follow the job (0.1.27): a plan row's Who names a job word (design, build, edit, review, write), and the job, not the persona, sets the stage's model and effort, from one line each in `tiers.conf`: design is Opus 5.5 at high, build, review and write Opus 5.5 at medium, edit Sonnet 5.5 at medium. A row can pin any other point; Fable is pinned only after Opus at high fell short, or for security or concurrency code. Stage chips carry the model and the effort, the stage checks both, and `/ck:cost history` shows cost by model and effort.
- Two endings (0.1.28): How we work tells a session that every message to the User ends with what is left in the session, in order, and the words for the first step ("Say merge 95"), or with "This session can be closed." It never says "nothing is needed". Until then the template itself told sessions to say so, and d20mob and hireling sessions said it while a merge, a "log it" and a branch deletion were still waiting.
- Every page names its project (0.1.29): review pages, gallery pages and `/ck:do` mockups carry the project's name in their title and banner line, found from the git repository's main checkout, so a d20mob page can be told apart in the artifact list. Until then the banner said "Code Katz · review page", and a d20mob staged plan was titled "Phase 9, the ten: staged plan".
- The model back in the title, and phases that carry on (0.1.30): `/ck:start` names a stage `[R1-P9-S5] [Robin Opus medium] ...`, with the model and effort its job runs at, and How we work 0.1.30 says a stage's session is opened only by `/ck:start` from its card. `/ck:plan` files a plan under the current release and numbers its phases from where the release's earlier plans left off (`plan.py next`), and `plan.py check` refuses two plans of one release that share a phase. Until then a d20mob coordinator wrote its own stage titles, which lost the model and the `R1` prefix, and a plan for Phase 9 was drafted as Phase 1 and renumbered by hand.
- One link for every page (0.1.31): How we work 0.1.31, Kai and the `/ck:do` draw step tell a session to publish every page it shows you with the Artifact tool, local pictures beside it, and give its `claude.ai` link, which opens in the browser; a page that cannot be published is opened in Chrome by the session. Until then How we work and Kai asked for a `file:///` link, which the Code tab opens in its file pane, and a d20mob Kai lane added addresses to paste.
- Fable 5.2 (0.1.32): River, Akira, Morgan, Sage, Jordan and Reiner run on `claude-fable-5-2`, set once in `tiers.conf`, and a plan pin of "Fable" opens on it. Fable 5.2 costs $8 in and $40 out per million tokens against 5.1's $10 and $50, with the same context, output and effort range.
- The install a session loads (0.1.33): `scripts/installs.py set` puts every install record of a channel on one version, and a session-start check says when the loaded ck is not the project's install. Chip names never fall back to the job word. Until then d20mob and hireling sessions ran ck 0.1.29 from 2026-11-07 to 2026-11-13: Claude Code reads the first install record of a repository, a worktree's included, and an old worktree's record on 0.1.29 came before the main folder's, which was set by hand each release. So 0.1.30's model in the title, and 0.1.31 and 0.1.32, never ran there, and chips read `[River write]`.
- Model names may be written down (0.1.34): How we work 0.1.34 drops the rule that kept AI model names out of commits and files. It came from d20mob's own rules (2026-10-04), contradicted ck's records, and led a d20mob session to blank the models in a panel memo.
- Iris welcomes AI art and credits the model (0.1.35): one Model Credit line per generated asset in `assets/MANIFEST.md`; her security and licensing section is gone.
- The release check (0.1.36): `installs.py verify` starts a fresh session in ck, d20mob and hireling and fails unless each loads the release, and `RELEASING.md` writes the release steps down for the first time, with that check and the changed command run in a d20mob worktree before a release counts as done.
- `/ck:issue` (0.1.37): files a tester's report into any repository's GitHub issue list, under its own form and labels, or as a comment on the issue that already covers it. The draft is shown in the chat and goes to GitHub only on `file`. Asked for by d20mob's bug sweep (stage K9-P1-S1); tried in d20mob and d20mob-web with test issues, since deleted.
- Checks that cost (0.1.38): How we work 0.1.38 adds a rule that a project's CI checks a change for its pull request and `main` only, skips records-only changes, and shares one job among short checks; Alex carries the cost line. It came from about 18,300 billed Actions minutes in 14 days across d20mob and hireling. ck's own `CLAUDE.md`, new, carries How we work 0.1.38 ([code-katz/ck#87](https://github.com/code-katz/ck/pull/87)).
- The ck-only fixes from the regression review of 0.1.19 to 0.1.36 (0.1.39): lanes and stage cards end with what is left and the words for the first step, or "This session can be closed."; a review page that cannot be published opens in Chrome; a test stops the newest How we work template from bringing back older wording; How we work 0.1.39 names each step's model and effort ([code-katz/ck#89](https://github.com/code-katz/ck/pull/89)).
- The plan's page stays current (0.1.40): `/ck:start` republishes a plan's review page to the same link each time it changes a State, and `plan.py page` keeps the link in the plan's `Page:` line ([#90](https://github.com/code-katz/ck/pull/90)).
- A worktree uses the project's team (0.1.41): a session in a worktree with no team file of its own reads the main checkout's, so a project that keeps `.claude/` out of git, as d20mob does, has one team everywhere ([#91](https://github.com/code-katz/ck/pull/91)).
- A controller is not done while its sessions run (0.1.42): How we work 0.1.42 counts a session this one started, still working or waiting on a merge or your word, as something left, so "This session can be closed." waits for it ([#92](https://github.com/code-katz/ck/pull/92)).
- An item plan of the release carries on after the release plan (0.1.43): `plan.py next`, which `/ck:plan` uses to number a new item plan's phases, now counts the release plan, `docs/build-plan.md`, for `R1`; in hireling it prints `R1 5` where it printed `R1 1` ([code-katz/ck#96](https://github.com/code-katz/ck/pull/96)).
- A README that sells ck (2026-11-17, no version change): the front page speaks to Claude users with a product idea who are not developers. Four selling points lead (you are the CEO; direct technical team members; established product lifecycle workflows; better accuracy and lower costs), then a short section for each, what you can do today and what is coming, and how to start. A roadmap table with check marks, versions and dates closes the page, and the full command reference sits below. It shows ck as actively developed and cites only recorded numbers ([code-katz/ck#103](https://github.com/code-katz/ck/pull/103), [#104](https://github.com/code-katz/ck/pull/104)).
- Robin's card loop, `/ck:cards` (0.1.45): when a bug is fixed, Robin re-tests just the steps that caught it and marks it verified or re-opens it. A bug a journey card catches starts with a `Test case:` line naming its rows (`09-D4`), as d20mob's bugs already do; the merge of its fix labels it `to verify`; `/ck:cards verify` lists those bugs and offers one card for a Robin session that re-runs only their cards, stops each at its last named row, and labels each bug `verified` or re-opens it with what Robin saw. Each run rebuilds the project's bug list page from GitHub, with its new pills. d20mob and hireling have both labels; in d20mob the list finds 15 bugs on 9 cards, all closed on 2026-11-19 ([code-katz/ck#109](https://github.com/code-katz/ck/pull/109) to [#113](https://github.com/code-katz/ck/pull/113)).
- A verify for a group (0.1.46): `/ck:cards verify` takes issue numbers, epics (an epic stands for its sub-issues) or a file, mixed freely, and lists only that group's bugs, with every other issue in it shown as "no card". A bug's row is read from its Test Case issue field first, then its `Test case:` line, and `/ck:issue` fills in the field when the project has one. Asked for when the first real use, re-checking d20mob's epic 728, could not be narrowed to the epic; `verify 728` now lists 3 bugs on 3 cards and 8 with no card ([code-katz/ck#115](https://github.com/code-katz/ck/pull/115)).
- Tasks and issue forms in `/ck:issue` (0.1.48): a report is a bug, a feature or a task, and a task uses the repository's task form or plain headings (What to do, Why, Done when) with the `(task) ` title. Every bug carries a Test case, its card rows or `none`, and `/ck:cards` reads `none` as no card and rows under a form's Test case box too. `/ck:issue` never sets `to verify` or `verified`. `/ck:issue templates` writes the bug, feature and task forms a repository lacks, adds a Test case box to its bug form, makes the two labels, and lists the issue types and field to add in GitHub's settings, all shown first and written only on `write`. Asked for when d20mob's #980 and #639, two tasks, were filed under the feature form; in d20mob it offers the task form and the bug form's Test case box, and nothing has been written there yet ([code-katz/ck#119](https://github.com/code-katz/ck/pull/119)).
- Lettered stage ids in the plan tool (0.1.49): a stage can be added between two others without renumbering, as `P32-S7b`, after S7 and before S8. `plan.py` find, card, set, rows, ready, refresh, page and check read it, with or without the item in front; the no-gap rule counts only the numbers, and a lettered stage needs its number's stage. A Follows name that does not start like a stage, such as a pull request, is read past. Asked for when d20mob's plan `2026-11-29-new-play-in-measure.md` gained S7b, S10b, S10c and S13a and `/ck:start` could not open their cards; on that plan they are now found, listed and carded ([code-katz/ck#122](https://github.com/code-katz/ck/pull/122)).
- Main is at 0.1.49. Each release is a branch from main, a pull request into main, a tag on main, and a GitHub release, in the steps `RELEASING.md` lists. The tests run on every pull request.
- Two channels: stable (the `code-katz` marketplace) and ck-next (a local marketplace, used by d20mob, hireling and the ck folder), stable on `v0.1.48` since 2026-11-28 and ck-next on `v0.1.49` since 2026-12-01. On Will's Mac every ck-next install record is on 0.1.49. A fresh session in ck, d20mob and hireling loads it from ck-next, and one in a folder without a project install loads it from stable. Rollback in a project is two commands.

**What's missing or fragile:**
- The memory gate has not yet been tried in an interactive session.
- 0.1.30 to 0.1.35 first reached d20mob and hireling on 2026-11-13, and only 0.1.33's chip names and 0.1.35's credit line have been seen working there. d20mob, hireling and ck have no team file yet, so each gets only the eight core seats, and d20mob's plan rows owned by Reiner, Tracy, Travolta or Piper get no card until they are invited.
- How the desktop app shows the cost line after a merge has not been seen; a test hook did not fire.
- A change to ck's "How we work" template reaches no project on its own. The question rule (0.1.14) and the finishing rule (0.1.24) were each copied into d20mob and hireling by hand. The stage's model rule (0.1.25) and the drawing's link rule (0.1.26) went in the same way on 2026-11-05 ([d6veteran/d20mob#400](https://github.com/d6veteran/d20mob/pull/400), [d6veteran/hireling#65](https://github.com/d6veteran/hireling/pull/65)), and How we work 0.1.28, with 0.1.27's model and effort, on 2026-11-06 ([d6veteran/d20mob#427](https://github.com/d6veteran/d20mob/pull/427), [d6veteran/hireling#104](https://github.com/d6veteran/hireling/pull/104)). How we work 0.1.30 went in on 2026-11-09, with the open stage titles shortened to fit the new tag ([d6veteran/d20mob#457](https://github.com/d6veteran/d20mob/pull/457), [d6veteran/hireling#110](https://github.com/d6veteran/hireling/pull/110)). How we work 0.1.31 is not in either yet, and both still carry the model-name sentence 0.1.34 removed.
- A stage's chip cannot open above its coordinator: the app takes a chip's model only at or below the coordinator's, and its effort the same. A Sonnet coordinator opens Opus stages on Sonnet, and each stops to ask for Opus.
- Asked for a raster image in d20mob on 0.1.36, Iris logs the credit line but still raises a commercial-use and originality check of her own; no ck text asks for it.
- Auto mode sometimes refuses to push a tag or create a GitHub release; then you run that step by hand, as for `v0.1.27`. It allowed both for `v0.1.28` to `v0.1.43`.
- Two faults from the regression review of 0.1.19 to 0.1.36 are left as they are, by your choice: `plan.py approve` does not run `check`, but `/ck:plan` checks a plan before it asks for approval, so only a hand edit in between gets past; and older stage names in d20mob (K6, by 13) and hireling (by 23) run past the 59-character limit, while `check` flags a long name in any new plan. The review is a draft page, not yet committed. d20mob still has no team file; 0.1.41 makes one, once set up with `/ck:team`, reach its worktrees.
- `/ck:cards verify` has not yet run a card: the first verify in d20mob, stage P3-S1 of its plan, is yours to start, on epic 728. Robin on Sonnet 5.5 has not yet run d20mob's simulator cards.
- `/ck:issue` setting the Test Case field has not yet run on a real issue. d20mob's older closed bugs that name their row only in their text show as "no card" until a one-time tidy fills in their field and line; that tidy is a d20mob session of its own. With nothing after verify, the list still finds bugs only by their `Test case:` line.
- `/ck:issue` has filed only test issues. In a repository whose `.git/info/exclude` has no `.ck/` line, adding it meets a permission prompt.
- ck2 is abandoned, and its repository is archived on GitHub (2026-11-15). Anything from it is rebuilt from scratch, if at all.

---

## Releases

ck reaches projects from two places. **Stable** is the `code-katz` marketplace on GitHub: a project that installs ck the normal way gets the version it points to, and it moves only after a release is tried. **ck-next** is a test marketplace on Will's Mac (`~/development/ck-next`): d20mob, hireling and the ck folder use it, so they get each release first. Each points to one version at a time.

| Version | Date | What it added | Served by |
|---|---|---|---|
| 0.1.1 | 2026-10-03 | The review loop proposes a change before it makes one | From `main` |
| 0.1.2 | 2026-10-03 | A direct `/ck:brief` reads the opportunity and market research | From `main` |
| 0.1.3 | 2026-10-04 | `/ck:brief` owns its run and its review | From `main` |
| 0.1.4 | 2026-10-05 | Length rules first; validators count; the rewrite may not grow | From `main` |
| 0.1.5 | 2026-10-05 | The PRD panel is opt-in (`--panel`) | From `main` |
| 0.1.6 | 2026-10-05 | Team, roadmap and market research become skills | From `main` |
| 0.1.7 | 2026-10-07 | A stopped run restarts at a named stage; workflow tests with stub agents | From `main` |
| 0.1.8 | 2026-10-07 | Fixes to the resume check | From `main` |
| 0.1.9 | 2026-10-07 | `/ck:next` shows the whole pipeline as a table | From `main` |
| 0.1.10 | 2026-10-12 | `/ck:do`, `/ck:plan`, `/ck:start` | Tag `v0.1.10` |
| 0.1.11 | 2026-10-19 | The question rule at session start | Tag `v0.1.11`; reverted in 0.1.12, not coming back |
| 0.1.12 | 2026-10-26 | `/ck:claude-md` | Tag `v0.1.12` |
| 0.1.13 | 2026-10-26 | The memory gate | Tag `v0.1.13` |
| 0.1.14 | 2026-10-26 | Questions in the message, never in the app's box | Tag `v0.1.14` |
| 0.1.15 | 2026-10-26 | Current models: Opus 5.5, Sonnet 5.5, Haiku 5.5 | Tag `v0.1.15` |
| 0.1.16 | 2026-10-27 | A shorter `/ck:start`; a bar in a code span stays in its table cell | Tag `v0.1.16` |
| 0.1.17 | 2026-10-27 | `/ck:start` puts up chips again | Tag `v0.1.17` |
| 0.1.18 | 2026-10-27 | A shorter `/ck:do` with no cost guess; its git steps in `scripts/do.sh` | Tag `v0.1.18` |
| 0.1.19 | 2026-10-28 | `/ck:cost`: a session's tokens and dollars by lane and kind, a cost line once there is a pull request, the table posted at merge | Tag `v0.1.19` |
| 0.1.20 | 2026-10-30 | A team per project: `.claude/ck-team.conf`, `/ck:team show`, `invite` and `drop`, a session paragraph naming the team, and casting only from it | Tag `v0.1.20` |
| 0.1.21 | 2026-10-30 | Short listings and a lighter memory gate (lean review R1 and R3) | Tag `v0.1.21` |
| 0.1.22 | none | Held for lanes, which did not ship | Not released |
| 0.1.23 | 2026-11-03 | A pull request's own cost, on the right pull request, with one line in the session | Tag `v0.1.23` |
| 0.1.24 | 2026-11-03 | Lane endings: no pipeline table or next command in a lane; How we work 0.1.24 | Tag `v0.1.24` |
| 0.1.25 | 2026-11-04 | The stage's model: a stage session on the wrong model stops and waits, whoever wrote its brief; How we work 0.1.25 | Tag `v0.1.25` |
| 0.1.26 | 2026-11-05 | The drawing's link: every message that shows or changes a drawing gives the page's link with the picture; How we work 0.1.26 | Tag `v0.1.26` |
| 0.1.27 | 2026-11-05 | The model and effort follow the job: five job words in Who, each a model and an effort in `tiers.conf`, pins for any other point, chips with both, cost by model and effort; How we work 0.1.27 | Tag `v0.1.27` |
| 0.1.28 | 2026-11-06 | Two endings: every message ends with what is left in the session or "This session can be closed.", never "nothing is needed"; How we work 0.1.28 | Tag `v0.1.28` |
| 0.1.29 | 2026-11-07 | Every page names its project: review pages, galleries and `/ck:do` mockups carry the project's name in their title and banner line, from the git repository's main checkout; `--project` overrides it | Tag `v0.1.29` |
| 0.1.30 | 2026-11-09 | The model back in the title, and phases that carry on: stage titles name the model and effort, stages open only through `/ck:start`, and a release's phases carry on from plan to plan (`plan.py next`); How we work 0.1.30 | Tag `v0.1.30` |
| 0.1.31 | 2026-11-09 | One link for every page: every page a session shows you is published and given as a `claude.ai` link, or opened in Chrome by the session when it cannot be; never a `file:///` link or an address to paste; How we work 0.1.31 | Tag `v0.1.31` |
| 0.1.32 | 2026-11-09 | Fable 5.2: the six judgment seats and Fable pins move from Fable 5.1 to the cheaper Fable 5.2 | Tag `v0.1.32` |
| 0.1.33 | 2026-11-13 | The install a session loads: `installs.py set` puts every install record on one version, a session-start check names a stale load, and chip names never fall back to the job word | Tag `v0.1.33` |
| 0.1.34 | 2026-11-13 | Model names may be written down: How we work 0.1.34 drops the rule against them | Tag `v0.1.34` |
| 0.1.35 | 2026-11-13 | Iris welcomes AI art and credits the model in `assets/MANIFEST.md` | Tag `v0.1.35` |
| 0.1.36 | 2026-11-13 | The release check: `installs.py verify` and `RELEASING.md` | Tag `v0.1.36` |
| 0.1.37 | 2026-11-14 | `/ck:issue` files a tester's report into a GitHub issue list, drafted first and filed on your word | Tag `v0.1.37` |
| 0.1.38 | 2026-11-14 | Checks that cost: How we work 0.1.38's CI rule, and Alex's cost line | Tag `v0.1.38` |
| 0.1.39 | 2026-11-14 | The ck-only fixes from the regression review: endings for lanes and cards, Chrome for an unpublished review page, a guard on How we work's wording | Tag `v0.1.39` |
| 0.1.40 | 2026-11-14 | The plan's page stays current: `/ck:start` republishes it on every State change | Tag `v0.1.40` |
| 0.1.41 | 2026-11-14 | A worktree uses the main checkout's team file | Tag `v0.1.41` |
| 0.1.42 | 2026-11-15 | How we work 0.1.42: a session that started others is not done while they run | Tag `v0.1.42` |
| 0.1.43 | 2026-11-15 | An item plan of the release carries on after the release plan, `docs/build-plan.md` | Tag `v0.1.43`; **stable** and **ck-next** |
| 0.1.44 | 2026-11-16 | ck no longer reads or writes a separate release log: its rules, release steps and commands drop it ([code-katz/ck#100](https://github.com/code-katz/ck/pull/100)) | Tag `v0.1.44` |
| 0.1.45 | 2026-11-19 | Robin's card loop, `/ck:cards`: re-run only the cards behind fixed bugs, and mark each one verified or re-open it ([code-katz/ck#113](https://github.com/code-katz/ck/pull/113)) | Tag `v0.1.45` |
| 0.1.46 | 2026-11-19 | `/ck:cards verify` takes a group (issue numbers, epics, a file); a bug's row comes from its Test Case field first ([code-katz/ck#115](https://github.com/code-katz/ck/pull/115)) | Tag `v0.1.46`; **stable** and **ck-next** |
| 0.1.47 | 2026-11-25 | Sable, a miniature painting advisor, joins the roster, with `/ck:sable` and a `ck:sable` subagent ([code-katz/ck#117](https://github.com/code-katz/ck/pull/117)) | Tag `v0.1.47`; **stable** and **ck-next** |
| 0.1.48 | 2026-11-28 | `/ck:issue` files tasks, puts a Test case (rows or `none`) on every bug, leaves the check labels to `/ck:cards`, and with `templates` sets up a repository's issue forms and labels ([code-katz/ck#119](https://github.com/code-katz/ck/pull/119)) | Tag `v0.1.48`; **stable** |
| 0.1.49 | 2026-12-01 | The plan tool reads lettered stage ids, such as `P32-S7b`, so a stage can be added between two others without renumbering ([code-katz/ck#122](https://github.com/code-katz/ck/pull/122)) | Tag `v0.1.49`; **ck-next** |

---

## ck2 features

Carried forward from the roadmap's revision 3 (2026-10-26). ck2 is abandoned: a feature that returns is rebuilt from scratch, as its own release. Built means it ran in ck2; planned means it was written down and never built. The last column is where each stands in ck now.

| # | Feature | What it does | In ck2 | Where it stands (2026-11-03) |
|---|---|---|---|---|
| 1 | **A team per project** | `.claude/ck-team.conf` invites or drops personas; `/ck:team` shows and changes it; every session is told who is on the team | Built | Done: 0.1.20, rebuilt and re-scoped; `/ck:noon` and the other switch commands work everywhere, with no warning line |
| 2 | **`/ck:proof`** | Any file, or a document written from a request, becomes a page you comment on until approved; with the proof loop rules and one document contract for a proposal, an analysis, or a note | Built | Removed: 0.1.13 already makes a proof page for any document |
| 3 | **Ask the owner first** | Before a judgment question reaches you, the stage's owning persona answers it on its own model, and the session asks with "<Owner> recommends" | Built | Not planned: a stage session already runs as its owner, on the owner's model |
| 4 | **Lanes for `/ck:do`** | A small task runs in background lanes (builder, checker, reducer, researcher, scout, writer) on its own branch, with a limit on the size of the change | Built | Not built: one persona session on a model chosen for the job wrote more correct code than lanes in one run of each stage, so 0.1.27 sets the model and effort by the job instead |
| 5 | **`/ck:start` as a phase coordinator** | One session per phase: a card per ready stage, or auto mode for the whole phase, and a hand-over at the phase's end; `plan.py` prints the board, ready stages, and cards | Built | Partly: 0.1.17 puts up a chip per ready stage; no auto mode or phase hand-over |
| 6 | **`/ck:lean`** | Asks whether a branch's code is as little as it needs to be | Built | Not planned; a one-off lean review was done instead ([ck: is it lean?](https://claude.ai/artifact/PKCgiGsjZroKmLVXXEjuuB)) |
| 7 | **The cost script** | `cost.py` prices a piece of work from session transcripts, by stage, phase, agent, and model | Built | Done: 0.1.19, `/ck:cost`, rebuilt small; 0.1.23 charges each pull request its own cost |
| 8 | **The cost report** | The cost as a published page with filters, by stage, lane, agent, model, and token type, with the dearest turns | Planned (ck2's only roadmap item) | Not planned: 0.1.19 prints a table |
| 9 | **The outcome loop** | A lean review that runs on its own at each phase's end, and every checker risk put to the stage's owner before the pull request reaches you | Planned (a proposal, two decisions open) | Not planned |
| 10 | **One config file** | `ck.conf` holds every model id and the core team, in place of `tiers.conf` | Built | Not planned: `tiers.conf` stays |
| 11 | **The writing rule at session start** | No em-dashes and plain technical English, in every session's context | Built | Covered: each project's "How we work" carries it (`/ck:claude-md`, 0.1.12) |
| 12 | **The style check** | `style.py` checks a document's headings, em-dashes, and word limits | Built | Not planned |
| 13 | **The instruction-file guard** | A hook refuses a `ck:` agent's edits to ck's own skills and profiles | Built; its Bash reader is in 0.1.13 | Partly: its Bash reader is inside 0.1.13's memory gate hook |
| 14 | **CI and Ruff** | The test suite and the lint check on every pull request, and a Run button when a merge is blocked | Built | Partly: CI on main since 2026-10-26; no Ruff |
| 15 | **Current models** | Opus 5.5 and Sonnet 5.5 for the craft and execution tiers | Built | Done: 0.1.15, with Haiku 5.5 for checkers |
| 16 | **Pipeline commands that stand alone** | Every pipeline command rebuilt on one shared loop (`pipeline.py`), each used on its own, with no required order and no pipeline table | Built | Not planned |
| 17 | **Shorter commands and fewer tests** | About 500 words per command, rare branches in a separate file; tests only for real code | Rules, applied in ck2's rewrite | Done for `/ck:start` (0.1.16), `/ck:do` (0.1.18) and the session listing (0.1.21); other commands not yet |

Dropped with ck2: its 0.2.0 release plan, which would have replaced ck in the `code-katz` marketplace.

---

## Opportunities: Prioritized

### Tier 1: Ship Next

| # | Opportunity | Why Now | Success Signal |
|---|---|---|---|
| 1 | **Try 0.1.19 to 0.1.43 in d20mob** (in progress since 2026-11-07; d20mob ran 0.1.29 until 2026-11-13) | Stable moved from `v0.1.19` to `v0.1.28` on 2026-11-06 ([code-katz/claude-plugins#11](https://github.com/code-katz/claude-plugins/pull/11)), to `v0.1.29` on 2026-11-07 ([#12](https://github.com/code-katz/claude-plugins/pull/12)), to `v0.1.30` on 2026-11-09 ([#13](https://github.com/code-katz/claude-plugins/pull/13)), to `v0.1.32` on 2026-11-10 ([#14](https://github.com/code-katz/claude-plugins/pull/14)), and to `v0.1.34`, `v0.1.35` and `v0.1.36` on 2026-11-13 ([#15](https://github.com/code-katz/claude-plugins/pull/15), [#16](https://github.com/code-katz/claude-plugins/pull/16), [#17](https://github.com/code-katz/claude-plugins/pull/17)), to `v0.1.38` on 2026-11-14 ([#18](https://github.com/code-katz/claude-plugins/pull/18)), to `v0.1.42` on 2026-11-15 ([#19](https://github.com/code-katz/claude-plugins/pull/19)), to `v0.1.43` the same day ([#20](https://github.com/code-katz/claude-plugins/pull/20)), to `v0.1.44` on 2026-11-17 ([#21](https://github.com/code-katz/claude-plugins/pull/21)), to `v0.1.45` on 2026-11-19 ([#22](https://github.com/code-katz/claude-plugins/pull/22)), and to `v0.1.46` the same day ([#23](https://github.com/code-katz/claude-plugins/pull/23)), at your word. 0.1.36, 0.1.38, 0.1.42 and 0.1.43 went to stable after their release check | `installs.py verify` passes for each release, and in d20mob: a memory save shows the proposal and then the approval prompt, `/ck:do` runs, `/ck:cost` prints a real table, the four checks in [code-katz/ck#51](https://github.com/code-katz/ck/pull/51) pass, a merge prints one cost line for the right pull request, a lane that runs a gate skill ends with only its finished sentence, a phase's stages open on their job word's model and effort with no ruling in the row, with `/ck:cost history` showing the cost of each, no session says "nothing is needed" with work waiting, each page ck publishes names d20mob (0.1.29), and a stage opened by `/ck:start` shows its model and effort in its title (0.1.30); if one fails, it is fixed in the next release, or stable goes back to `v0.1.19` |
| 2 | **Measure d20mob's 400K auto-compact test** (in progress since 2026-11-07) | The compaction evaluation chose this over a ck feature. The setting went into d20mob's local settings on 2026-10-30, and the baseline is saved | On 2026-11-06, a pass or fail against the baseline; the prediction is $116 to $154 a week saved, in API-equivalent dollars |

### Tier 2: High Value, Plan for Next Sprint

| # | Opportunity | User Need | Assumptions to Validate |
|---|---|---|---|
| 1 | **The lean review's remaining recommendations** ([ck: is it lean?](https://claude.ai/artifact/PKCgiGsjZroKmLVXXEjuuB)); R1 and R3 shipped in 0.1.21 | Fewer tokens per session and per command | Each one is weighed on its own, by tokens saved per week |
| 2 | **Template changes reach projects** | A rule fixed in ck's "How we work" template is missing from every project until someone copies it by hand; d20mob's questions came as chips because of this | A changed sentence can go into a reviewed section as a one-line edit, with no redraft; `scripts/claude-md.py status` already reports "behind: yes" |
| 3 | **A release in one command** | About eight hand steps per release (tag, GitHub release, ck-next's four fields, the cache, the installs, the check), now written down in `RELEASING.md`; 0.1.35 skipped the installs and the check, and reached no project until 0.1.36 | One script can run `RELEASING.md` steps 4 to 7, taking a release's record from its commit title and the pull request's description; `installs.py set` and `verify` (0.1.33, 0.1.36) are two of its steps already; now as the next release, with its own plan |
| 4 | **A code-quality review command** | One ck command reviews a project's code, or one area of it, for quality: patterns and practices, duplication, complexity to simplify, dead code, dependency versions, and overall maintainability, and ends in a page of findings you comment on. Today nothing covers dead code, dependency versions or a whole project; ck2's `/ck:lean` and the outcome loop were not planned | It can reuse Claude Code's own `/simplify` (reuse, simplification, efficiency) and `/code-review` (bugs) instead of rebuilding them; findings ranked by upkeep saved are worth the tokens a run costs. A design session investigates first, then you choose |

| 5 | **Robin's card loop, `/ck:cards`** (design approved 2026-11-19, [the proposal](https://claude.ai/artifact/44exM7SXQhukzHi5RKQj9D); built in 0.1.45, first verify in d20mob next) | A bug a journey card catches names its rows (`Test case: 09-D4`); its fix's merge labels it `to verify`; `/ck:cards verify` re-runs only those cards and labels it `verified` or re-opens it with what Robin saw. Today you ask for each re-run and each re-open by hand, as in hireling on 2026-11-18 | Robin on Sonnet 5.5 at medium handles d20mob's simulator cards (only Opus has run them); stopping a card at its last named row cuts a verify run below hireling's $13.00 for 4 cards |

### Tier 3: Strategic / Longer Horizon

| # | Opportunity | Strategic Value | Why Not Now |
|---|---|---|---|
| 1 | `/ck:feature`, `/ck:bugfix`, `/ck:gtm` | Build from the definition | `/ck:plan`, `/ck:start` and `/ck:do` cover building now; ongoing work comes first |
| 2 | The 90-day persona prune | A roster sized by evidence | The usage log has not been read yet |

---

## Recommended Sequencing

```
Now:   d20mob's K9 bug sweep on 0.1.43 (stable and ck-next), checking 0.1.19 to 0.1.43, `/ck:issue` among them; measuring d20mob's 400K auto-compact test (both in progress)
Next:  a release in one command, with its own plan; the model-name sentence out of d20mob's and hireling's How we work; the code-quality review command's design
Later: the code-quality review command; template changes reach projects; the lean review's remaining recommendations
```

---

## Open Questions

1. Is the install drill on Clare's machine still wanted?
2. Why does idle compaction never fire in the sessions the evaluation measured, and should it be reported to Anthropic?
3. Should ck tell you to start a coordinator on the highest model and effort its plan's stages use (Opus, or Fable for a pinned stage), since a chip cannot open above its coordinator?
4. Should Iris say outright that no licensing check applies to generated art, since without it she still raises one of her own?

---

## OKR

**Objective:** ck serves ongoing work in an active project with fewer steps and fewer tokens.

| Key Result | Target | Current |
|---|---|---|
| Releases tried in d20mob before they go stable | every release | 0.1.17 tried in hireling; 0.1.19 went to stable untried (2026-10-28); 0.1.20 to 0.1.28 went to stable untried (2026-11-06); 0.1.29 went to stable untried (2026-11-07); 0.1.30 went to stable untried (2026-11-09); 0.1.31 and 0.1.32 went to stable untried (2026-11-10); 0.1.34 and 0.1.35 went to stable before their release check (2026-11-13); 0.1.36 went to stable after it (2026-11-13), the first release to do so; 0.1.37 and 0.1.38 each passed it, and 0.1.38 went to stable (2026-11-14); 0.1.39, 0.1.41, 0.1.42 and 0.1.43 each passed it, and 0.1.42 and 0.1.43 went to stable (2026-11-15); 0.1.45 and 0.1.46 each passed it and went to stable (2026-11-19) |
| Releases rolled back after going stable | 0 | 0 |

---

## Revision History

## [2026-12-01] 0.1.49 shipped: lettered stage ids in the plan tool

**Change Type:** `update`
**Triggered by:** `user`
**Items Affected:** Current State Snapshot, Releases

### What Changed
0.1.49 is added to Releases ([code-katz/ck#122](https://github.com/code-katz/ck/pull/122)), on ck-next; stable stays on 0.1.48 until your word. The plan tool, the plan contract and check accept a stage id with one lowercase letter after its number, such as `P32-S7b`. The release check passed: a fresh session in ck, d20mob and hireling loads 0.1.49, and on d20mob's real plan `find R1-P32-S10c` finds its row and `rows` lists the four lettered stages. The two-channel line now reads stable on 0.1.48 and ck-next on 0.1.49.

### Why
d20mob's plan was amended with lettered stages, and `find`, `card` and `set` said "no stage" for them, so `/ck:start` could not open their cards.

### Open Questions Resolved / Added
- Resolved: "comes before" in a Follows still means higher in the file; you chose to move the d20mob plan's S11 and S12 rows below S10b rather than change the rule.
- Added: none.

---

## [2026-11-28] Stable on 0.1.48

**Change Type:** `update`
**Triggered by:** `user`
**Items Affected:** Current State Snapshot, Releases

### What Changed
Stable moves to `v0.1.48` ([code-katz/claude-plugins#25](https://github.com/code-katz/claude-plugins/pull/25)) at your word. On your Mac the 15 stable install records moved from 0.1.47 to 0.1.48, and a fresh session in `~/development`, a folder without its own install, loads 0.1.48 from stable. The two-channel line now reads both on 0.1.48.

### Why
You asked for the latest and the plugin to be on 0.1.48.

### Open Questions Resolved / Added
- Resolved: none.
- Added: none.

---

## [2026-11-28] 0.1.48 shipped: tasks, a Test case on every bug, and issue templates

**Change Type:** `update`
**Triggered by:** `user`
**Items Affected:** Current State Snapshot, Releases

### What Changed
0.1.48 is added to Releases ([code-katz/ck#119](https://github.com/code-katz/ck/pull/119)), on ck-next; stable stays on 0.1.47 until your word. `/ck:issue` sorts a report into a bug, a feature or a task; every bug carries a Test case, its card rows or `none`; it never sets `to verify` or `verified`; and `/ck:issue templates` sets up a repository's issue forms, the Test case box and the two labels on the word `write`. A merged fix now labels `to verify` only a bug that names rows. The release check passed: a fresh session in ck, d20mob and hireling loads 0.1.48, and in d20mob the cards script lists #980 and #639 as no card and `templates` offers the task form and the bug form's Test case box, writing nothing. The two-channel line now reads stable on 0.1.47 and ck-next on 0.1.48.

### Why
d20mob's #980 and #639 are tasks filed under the feature form, because no task form existed. Will settled this build from 2026-11-26 to 2026-11-28.

### Open Questions Resolved / Added
- Resolved: none.
- Added: whether to run `/ck:issue templates` in d20mob and write its task form, on your word.

---

## [2026-11-25] 0.1.47 shipped: Sable; stable on 0.1.47

**Change Type:** `update`
**Triggered by:** `user`
**Items Affected:** Current State Snapshot, Releases

### What Changed
Stable moves to `v0.1.47` ([code-katz/claude-plugins#24](https://github.com/code-katz/claude-plugins/pull/24)) at your word. 0.1.47 is added to Releases ([code-katz/ck#117](https://github.com/code-katz/ck/pull/117)), on stable and ck-next. Sable, a miniature painting advisor, joins the roster as a Craft seat on Opus 5.5, with a `/ck:sable` switch command and a `ck:sable` subagent. She is not on any project's team until invited with `/ck:team invite sable`. The release check passed: a fresh session in ck, d20mob and hireling loads 0.1.47, and d20mob's installed copy has her roster row, agent and skill. Her command was not run in a session. The two-channel line now reads 0.1.47. The branches left from the 0.1.44, 0.1.45 and 0.1.46 pins were deleted, and five older pin branches (0.1.17 to 0.1.38) still sit in claude-plugins.

### Why
A new persona for painting miniatures. Stable moves with each release, as it did for 0.1.44 to 0.1.46.

### Open Questions Resolved / Added
- Resolved: none.
- Added: none.

---

## [2026-11-19] 0.1.46 shipped: a verify for a group; stable on 0.1.46

**Change Type:** `update`
**Triggered by:** `user`
**Items Affected:** Current State Snapshot, Releases, Tier 1, OKR

### What Changed
Stable moves to `v0.1.45` ([code-katz/claude-plugins#22](https://github.com/code-katz/claude-plugins/pull/22)) and then to `v0.1.46` ([#23](https://github.com/code-katz/claude-plugins/pull/23)), each at your word. 0.1.46 is added to Releases ([code-katz/ck#115](https://github.com/code-katz/ck/pull/115)), on stable and ck-next. `/ck:cards verify` takes a group after "verify": issue numbers, epics or a file, mixed freely; a bug in the group with no row shows as "no card". A bug's row is read from its Test Case issue field first, then its `Test case:` line, and nowhere else; `/ck:issue` fills in the field when the project has one, and titles stay as they are. Your choices, in order: all three ways of naming a group under one rule; rows only from the field or the line, with a one-time tidy of d20mob's older bugs; one build session rather than a staged plan. The release check passed: a fresh session in ck, d20mob and hireling loads 0.1.46, and in d20mob `verify 728` lists 3 bugs on 3 cards and 8 with no card, #700's row read from its field. The README's `/ck:cards` row names the group.

### Why
The first real use of 0.1.45 was re-checking the bugs of d20mob's epic 728, and the command could only take every unchecked bug in the project. Four of the epic's bugs name their row only in their text, so they wait for the tidy.

### Open Questions Resolved / Added
- Resolved: none.
- Added: none.

---

## [2026-11-19] 0.1.45 shipped: Robin's card loop

**Change Type:** `update`
**Triggered by:** `user`
**Items Affected:** Current State Snapshot, Releases, Tier 2

### What Changed
0.1.45 is added to Releases ([code-katz/ck#113](https://github.com/code-katz/ck/pull/113)), on ck-next, with stable on `v0.1.44`. What works gains `/ck:cards`, built in four stages on one item branch ([#109](https://github.com/code-katz/ck/pull/109) the command's words, [#110](https://github.com/code-katz/ck/pull/110) the script and the label after a merge, [#111](https://github.com/code-katz/ck/pull/111) the bug list page, [#112](https://github.com/code-katz/ck/pull/112) 12 tests) and released as one. The design kept d20mob's own `Test case:` line, so no issue was rewritten, and dropped the drawing stage, since the triage page's pills were already HTML. Tier 2 row 5 is marked built. The release check passed: a fresh session in ck, d20mob and hireling loads 0.1.45, and in a d20mob worktree the verify list finds 15 bugs on 9 cards, one more than the plan's 14, all closed on 2026-11-19 with a test case. The plan's board marks every stage done but the first verify, P3-S1.

### Why
You asked for each re-run and each re-open by hand before this release. The first verify in d20mob will show whether Robin on Sonnet 5.5 can run its simulator cards, and what a verify run costs against hireling's $13.00 for 4 cards.

### Open Questions Resolved / Added
- Resolved: none.
- Added: none.

---

## [2026-11-19] Robin's card loop: the design approved

**Change Type:** `add`
**Triggered by:** `user`
**Items Affected:** Tier 2

### What Changed
Tier 2 gains Robin's card loop as row 5, from the approved proposal of stage R46-S1 ([the page](https://claude.ai/artifact/44exM7SXQhukzHi5RKQj9D)). Your five choices: a bug's state is kept in two labels, `to verify` and `verified`, with open meaning to fix; a new command, `/ck:cards`, runs all cards, the cards named, or `verify`; a run's draft issues are shown on one ck review page and filed on one `file`; Robin runs on Sonnet 5.5 at medium; the first build has a card stopped at its last named row, a regression re-opening its old bug, and a bug list page in the style of d20mob's triage page of 2026-11-19, while known bugs read from GitHub waits for each project's own lane. The build order: Kai draws the page's four new pills (Opus 5.5, high), River writes the command (Opus 5.5, medium), Akira builds `scripts/cards.py` and one new step after a merge (Opus 5.5, medium), Robin tests the script (Opus 5.5, medium), Alex releases it and tries it in d20mob (Opus 5.5, medium). No version change: records only.

### Why
You run this loop by hand today: in hireling on 2026-11-18 you asked for the cards behind closed bugs to be re-run and for the ones not fixed to be re-opened, about six messages and a hand-written brief. Past runs cost $13.00 (hireling, 4 cards, Sonnet) to $53.94 (d20mob, 15 cards, Opus), and none uses hosted-check minutes; the loop keeps it that way, since its labels and comments start no workflow and the label after a merge is set on your Mac.

### Open Questions Resolved / Added
- Resolved: none.
- Added: none.

---

## [2026-11-17] A README that sells ck

**Change Type:** `complete`
**Triggered by:** `user`
**Items Affected:** What works well

### What Changed
README.md is rewritten for Claude users who are not developers, in two merges (#103, #104). It leads with four selling points in a grid, sells each in plain words, adds three lessons from running Claude like a team lead (you set the pace of review, each role is written down once, a fresh pair of eyes checks the work), and ends with a roadmap table of check marks, versions and dates. The full command table, document paths, models and development notes move under Reference. No version change: only the README changed.

### Why
You want to share ck with people who build products on Claude, and the old README was written for developers. ck is active, so the README presents it that way and errs on the side of its value, citing only numbers in these records: 60% to 80% fewer words read per run on the busiest commands, and a mid-priced model matching the strongest on coding at about a fifth of the cost.

### Open Questions Resolved / Added
- Resolved: none.
- Added: none.

---

## [2026-11-15] Tier 1, sequencing and OKR brought up to 0.1.43

**Change Type:** `complete`
**Triggered by:** `user`
**Items Affected:** What's missing or fragile; Tier 1 item 1; Recommended Sequencing; OKRs

### What Changed
Four lines that stopped at 0.1.38 now run to 0.1.43: the auto-mode line under what is missing, Tier 1 item 1's title and its stable releases after their check, the "Now" line of the sequencing, and the OKR on releases tried before stable, which now names 0.1.39, 0.1.41, 0.1.42 and 0.1.43 as passing the release check.

### Why
You asked whether the roadmap was updated; these four lines had been missed when 0.1.39 to 0.1.43 were logged.

### Open Questions Resolved / Added
- Resolved: none.
- Added: none.

---

## [2026-11-15] 0.1.43 shipped; stable and ck-next on 0.1.43

**Change Type:** `complete`
**Triggered by:** `delivery`
**Items Affected:** Snapshot; What's missing or fragile; Releases; Tier 1 item 1

### What Changed
Releases gains 0.1.43 (an item plan of the release carries on after the release plan, [code-katz/ck#96](https://github.com/code-katz/ck/pull/96)), tagged and passing its release check. Stable moved from `v0.1.42` to `v0.1.43` ([code-katz/claude-plugins#20](https://github.com/code-katz/claude-plugins/pull/20)), and ck-next serves 0.1.43. The `plan.py next` line under what is missing is gone; the two faults left by your choice stay.

### Why
You chose to fix the third open fault from the regression review in ck, after asking why ck should change for hireling: `docs/build-plan.md` is the release plan `/ck:plan` itself writes, so any project on ck's normal path would have met it. You then said to move stable to 0.1.43.

### Open Questions Resolved / Added
- Resolved: none.
- Added: none.

---

## [2026-11-15] Stable on 0.1.42; two review faults left as they are

**Change Type:** `decision`
**Triggered by:** `user`
**Items Affected:** Snapshot; What's missing or fragile; Releases; Tier 1 item 1

### What Changed
Stable moved from `v0.1.38` to `v0.1.42` ([code-katz/claude-plugins#19](https://github.com/code-katz/claude-plugins/pull/19)), and every install record of both channels is on 0.1.42. Of the three regression-review faults still open, `plan.py next` missing hireling's older plan is being fixed; the other two, `plan.py approve` not running `check` and older stage names past the limit, are left as they are, with the reason beside each under what is missing.

### Why
You said "move to 1.42" once 0.1.39 to 0.1.42 had each passed their release check. On the faults: `/ck:plan` already checks a plan before approval, and `check` already flags a long name in a new plan, so neither fix would save you a step; a new hireling plan restarting at Phase 1 would.

### Open Questions Resolved / Added
- Resolved: none.
- Added: none.

---

## [2026-11-15] 0.1.39 to 0.1.42 shipped; ck-next on 0.1.42

**Change Type:** `complete`
**Triggered by:** `delivery`
**Items Affected:** Snapshot; What's missing or fragile; Releases

### What Changed
Releases gains 0.1.39 (the ck-only fixes from the regression review, [code-katz/ck#89](https://github.com/code-katz/ck/pull/89)), 0.1.40 (the plan's page stays current, [#90](https://github.com/code-katz/ck/pull/90)), 0.1.41 (a worktree uses the project's team, [#91](https://github.com/code-katz/ck/pull/91)) and 0.1.42 (a controller is not done while its sessions run, [#92](https://github.com/code-katz/ck/pull/92)), each tagged. ck-next serves 0.1.42; stable stays on 0.1.38. What is missing names the three regression-review faults still open.

### Why
You asked for a review of 0.1.19 to 0.1.31 for regressions and conflicts, later widened to 0.1.36. It found 16, and you chose to fix the ck-only ones first (0.1.39), then d20mob's missing team in worktrees (0.1.41). A controller session then told you it could be closed while a session it started was still running, and you judged that a ck rule gap (0.1.42).

### Open Questions Resolved / Added
- Resolved: none.
- Added: none.

---

## [2026-11-15] ck2 archived on GitHub

**Change Type:** `decision`
**Triggered by:** `user`
**Items Affected:** What's missing or fragile; Open Questions

### What Changed
`code-katz/ck2` is archived on GitHub, so it is read-only. The ck2 line under what is missing says so, and Open Question 2 is answered and removed; the questions after it move up one.

### Why
You said "we are going to abandon ck2" and chose to archive it. It can be unarchived in its settings. The few files in the ck2 folder on the Mac that were never pushed are left as they are.

### Open Questions Resolved / Added
- Resolved: what happens to the ck2 repository (archived on GitHub).
- Added: none.

---

## [2026-11-14] 0.1.37 and 0.1.38 shipped; stable and ck-next on 0.1.38

**Change Type:** `complete`
**Triggered by:** `delivery`
**Items Affected:** Snapshot; What's missing or fragile; Releases; Tier 1 item 1; Recommended Sequencing; OKRs

### What Changed
Releases gains 0.1.37 (`/ck:issue`, [code-katz/ck#85](https://github.com/code-katz/ck/pull/85)) and 0.1.38 (Checks that cost, [#86](https://github.com/code-katz/ck/pull/86)), each tagged and each passing its release check. ck's own `CLAUDE.md` came in as [#87](https://github.com/code-katz/ck/pull/87). Stable moved from `v0.1.36` to `v0.1.38` ([code-katz/claude-plugins#18](https://github.com/code-katz/claude-plugins/pull/18)), and ck-next serves 0.1.38. Every install record of both channels is on 0.1.38. The sequencing names d20mob's K9 bug sweep, which `/ck:issue` was built for.

### Why
d20mob's bug sweep asked for a command that files a tester's report, and you had it made for any repository. You measured about 18,300 billed Actions minutes in 14 days across d20mob and hireling, and chose a rule in How we work so no project's checks grow that way again. You then said to move stable up.

### Open Questions Resolved / Added
- Resolved: none.
- Added: none.

---

## [2026-11-13] 0.1.33 to 0.1.36 shipped; stable and ck-next on 0.1.36

**Change Type:** `complete`
**Triggered by:** `delivery`
**Items Affected:** Snapshot; What's missing or fragile; Releases; Tier 1 item 1; Tier 2 item 3; Recommended Sequencing; Open Questions; OKRs

### What Changed
Releases gains 0.1.33 (the install a session loads, [code-katz/ck#80](https://github.com/code-katz/ck/pull/80)), 0.1.34 (model names may be written down, [#81](https://github.com/code-katz/ck/pull/81)), 0.1.35 (Iris credits the model, [#83](https://github.com/code-katz/ck/pull/83)) and 0.1.36 (the release check, [#82](https://github.com/code-katz/ck/pull/82)), each tagged. Stable moved to `v0.1.34`, `v0.1.35` and `v0.1.36` on the same day, and ck-next serves 0.1.36. Every install record of both channels is on 0.1.36, and a fresh session in ck, d20mob, hireling and `~/development` loads it. The snapshot's line on `claude plugin update` moving the wrong install is replaced by its cause and fix. A release in one command moves to the next release, with `installs.py set` and `verify` as two of its steps.

### Why
A new d20mob coordinator named its chips `[River write]`, after you had been told three times the model was back in the title. d20mob and hireling had run 0.1.29 since 2026-11-07, because Claude Code reads a repository's first install record and an old worktree's came first; the releases were checked only in the ck folder. You then asked for model names to be allowed, for 0.1.34 and then 0.1.36 on stable, and, disappointed with the slop in ck, for a check that a release runs in d20mob before it counts as done.

### Open Questions Resolved / Added
- Resolved: none.
- Added: should ck tell you to start a coordinator on the highest model its stages use (question 4); should Iris say that no licensing check applies (question 5).

---

## [2026-11-10] Stable on 0.1.32

**Change Type:** `complete`
**Triggered by:** `delivery`
**Items Affected:** Snapshot; What's missing or fragile; Releases; Tier 1 item 1; Recommended Sequencing; OKRs

### What Changed
Stable moved from `v0.1.30` to `v0.1.32` ([code-katz/claude-plugins#14](https://github.com/code-katz/claude-plugins/pull/14)), so stable and ck-next serve the same version again, and the user-wide stable install on Will's Mac went from 0.1.30 to 0.1.32. 0.1.31 is served by neither channel. The d20mob trial now covers 0.1.19 to 0.1.32.

### Why
You asked to pin stable to 0.1.32. The OKR row records 0.1.31 and 0.1.32 going to stable untried.

### Open Questions Resolved / Added
- Resolved: none.
- Added: none.

---

## [2026-11-09] 0.1.32 shipped: Fable 5.2; ck-next on 0.1.32

**Change Type:** `complete`
**Triggered by:** `delivery`
**Items Affected:** Snapshot; What's missing or fragile; Releases; Tier 2 item 3; Recommended Sequencing

### What Changed
Releases gains 0.1.32 (Fable 5.2, [code-katz/ck#76](https://github.com/code-katz/ck/pull/76)), tagged `v0.1.32`, and ck-next serves it. Stable stays on 0.1.30. The main ck, d20mob and hireling installs run 0.1.32, all three set by hand. A release in one command moves to 0.1.33.

### Why
You said "Fable 5.2 is out, we need to update". Fable 5.2 costs less than 5.1 for the same context, output and effort range, so the judgment seats move with no tradeoff.

### Open Questions Resolved / Added
- Resolved: none.
- Added: none.

---

## [2026-11-09] 0.1.31 shipped: one link for every page; ck-next on 0.1.31

**Change Type:** `complete`
**Triggered by:** `delivery`
**Items Affected:** Snapshot; What's missing or fragile; Releases; Tier 2 item 3; Recommended Sequencing

### What Changed
Releases gains 0.1.31 (one link for every page, [code-katz/ck#74](https://github.com/code-katz/ck/pull/74)), tagged `v0.1.31`, and ck-next serves it. Stable stays on 0.1.30. The main ck, d20mob and hireling installs run 0.1.31; d20mob and hireling were set by hand again. How we work 0.1.31 is not yet in d20mob or hireling. The record that How we work 0.1.30 is open for both is corrected: both pull requests merged on 2026-11-09. Tier 2 item 3, a release in one command, moves after 0.1.32, which another session is preparing.

### Why
You asked why a session sometimes gives you a link that opens in Chrome and sometimes an address to paste. How we work and Kai asked for `file:///` links, which do not open in Chrome from the Code tab, while `/ck:do` published the page. You chose one rule: publish every page and give its `claude.ai` link.

### Open Questions Resolved / Added
- Resolved: none.
- Added: none.

---

## [2026-11-09] Stable on 0.1.30

**Change Type:** `update`
**Triggered by:** `user request`
**Items Affected:** Snapshot; What's missing or fragile; Releases; Tier 1 item 1; Recommended Sequencing; OKR

### What Changed
Stable moved from `v0.1.29` to `v0.1.30` ([code-katz/claude-plugins#13](https://github.com/code-katz/claude-plugins/pull/13)), so stable and ck-next serve the same version again, and the user-wide stable install on Will's Mac went from 0.1.19 to 0.1.30. How we work 0.1.30 is open for d20mob and hireling. The d20mob trial now covers 0.1.19 to 0.1.30.

### Why
You asked to roll 0.1.30 out to hireling, ck and d20mob and put it on stable. The OKR row records 0.1.30 going to stable untried.

### Open Questions Resolved / Added
- Resolved: none.
- Added: none.

---

## [2026-11-09] 0.1.30 shipped: the model back in the title, and phases that carry on; ck-next on 0.1.30

**Change Type:** `complete`
**Triggered by:** `delivery`
**Items Affected:** Snapshot; What's missing or fragile; Releases; Tier 2 item 3; Recommended Sequencing

### What Changed
Releases gains 0.1.30 (the model back in the title, and phases that carry on, [code-katz/ck#72](https://github.com/code-katz/ck/pull/72)), tagged `v0.1.30`, and ck-next serves it. Stable stays on 0.1.29. The main ck, d20mob and hireling installs run 0.1.30. A release in one command moves to 0.1.31.

### Why
Three d20mob Phase 9 sessions opened without the model or the `R1` prefix in their titles, because the coordinator wrote them itself instead of running `/ck:start`, and a plan asked for as Phase 9 was drafted as Phase 1, since ck numbered every plan's phases from 0 or 1. `claude plugin update` updated the main ck folder; the d20mob and hireling main installs were set by hand again. d20mob and hireling still carry How we work 0.1.28 until they take 0.1.30 with `/ck:claude-md`.

### Open Questions Resolved / Added
- Resolved: none.
- Added: none.

---

## [2026-11-07] Stable on 0.1.29

**Change Type:** `update`
**Triggered by:** `user request`
**Items Affected:** Snapshot; What's missing or fragile; Releases; Tier 1 item 1; Recommended Sequencing; OKR

### What Changed
Stable moved from `v0.1.28` to `v0.1.29` ([code-katz/claude-plugins#12](https://github.com/code-katz/claude-plugins/pull/12)), so stable and ck-next serve the same version again. The d20mob trial now covers 0.1.19 to 0.1.29.

### Why
You asked to move stable to 0.1.29. The OKR row records 0.1.29 going to stable untried.

### Open Questions Resolved / Added
- Resolved: none.
- Added: none.

---

## [2026-11-07] 0.1.29 shipped: every page names its project; ck-next on 0.1.29

**Change Type:** `complete`
**Triggered by:** `delivery`
**Items Affected:** Snapshot; What's missing or fragile; Releases; Tier 1 item 1; Tier 2 item 3; Recommended Sequencing

### What Changed
Releases gains 0.1.29 (every page names its project, [code-katz/ck#68](https://github.com/code-katz/ck/pull/68)), tagged `v0.1.29`, and ck-next serves it. Stable stays on 0.1.28. The main ck, d20mob and hireling installs run 0.1.29. The d20mob trial now runs on ck-next 0.1.29 and checks that each page names d20mob. A release in one command moves to 0.1.30.

### Why
A d20mob staged plan was published as "Phase 9, the ten: staged plan" under "Code Katz · review page", so nothing on it said d20mob. `claude plugin update` updated the main ck folder; the d20mob and hireling main installs were set by hand again.

### Open Questions Resolved / Added
- Resolved: none.
- Added: none.

---

## [2026-11-07] Tier 1 in progress; a code-quality review command in Tier 2

**Change Type:** `add`
**Triggered by:** `user request`
**Items Affected:** Tier 1 items 1 and 2; Tier 2 item 4; Recommended Sequencing

### What Changed
Both Tier 1 items are in progress: trying 0.1.19 to 0.1.28 in d20mob, and measuring the 400K auto-compact test. Tier 2 gains item 4, a code-quality review command: one ck feature that reviews a project's code for patterns and practices, duplication, complexity, dead code, dependency versions and maintainability.

### Why
You asked whether the roadmap had such a command; it did not. Claude Code's `/simplify` and `/code-review` already cover part of it for a single change, so the design looks first at reusing them, and adds only what they leave out.

### Open Questions Resolved / Added
- Resolved: none.
- Added: can a ck command call `/simplify` and `/code-review` and gather their findings with its own on one page?

---

## [2026-11-07] Stable on 0.1.28; How we work 0.1.28 in d20mob and hireling

**Change Type:** `progress`
**Triggered by:** `delivery`
**Items Affected:** Snapshot; What's missing or fragile; Releases; Tier 1 (items 1 and 2 joined, item 4 done); Recommended Sequencing; OKR

### What Changed
On 2026-11-06 stable moved from `v0.1.19` to `v0.1.28` ([code-katz/claude-plugins#11](https://github.com/code-katz/claude-plugins/pull/11)), so stable and ck-next serve the same version, and d20mob and hireling took How we work 0.1.28 ([d6veteran/d20mob#427](https://github.com/d6veteran/d20mob/pull/427), [d6veteran/hireling#104](https://github.com/d6veteran/hireling/pull/104)), which leaves Tier 1. Trying 0.1.19 by hand and trying ck-next in d20mob become one item: try 0.1.19 to 0.1.28 in d20mob.

### Why
You asked to move the marketplace to 0.1.28. Both projects' sections matched the 0.1.26 template word for word, so only the four rules that changed and the stamp were replaced, by hand, instead of a full `/ck:claude-md` redraft. The OKR row now records 0.1.20 to 0.1.28 going to stable untried.

### Open Questions Resolved / Added
- Resolved: none.
- Added: none.

---

## [2026-11-06] 0.1.28 shipped: two endings, never "nothing is needed"; ck-next on 0.1.28

**Change Type:** `complete`
**Triggered by:** `delivery`
**Items Affected:** Snapshot; What's missing or fragile; Releases; Tier 1 items 2 and 4; Tier 2 item 3; Recommended Sequencing; OKR

### What Changed
Releases gains 0.1.28 (two endings, [code-katz/ck#64](https://github.com/code-katz/ck/pull/64)), tagged `v0.1.28`, and ck-next serves it. Stable stays on 0.1.19. The main ck, d20mob and hireling installs run 0.1.28. The How we work item now asks for 0.1.28, and the ck-next trial covers it. A release in one command moves to 0.1.29.

### Why
In a hireling lane the session told you "Nothing is needed from you on this record yet", and when asked, said the merge of pull request 95 was still needed. ck's own template had told sessions to say so since 0.1.12. `claude plugin update` updated the main ck folder; the d20mob and hireling main installs were set by hand again.

### Open Questions Resolved / Added
- Resolved: none.
- Added: none.

---

## [2026-11-05] 0.1.27 shipped: the model and effort follow the job; ck-next on 0.1.27

**Change Type:** `complete`
**Triggered by:** `delivery`
**Items Affected:** Snapshot; Releases; ck2 features row 4; Tier 1 (item 1 done, the rest renumbered, items 2 and 4 widened); Tier 2 item 3 added; Recommended Sequencing; Open Questions; OKR

### What Changed
Releases gains 0.1.27 (the model and effort follow the job, [code-katz/ck#62](https://github.com/code-katz/ck/pull/62)), tagged `v0.1.27`, and ck-next serves it. Stable stays on 0.1.19. Tier 1 item 1, lanes or the small release, is done as the small release and leaves the list; the others move up one. Trying ck-next in d20mob now covers 0.1.27's job words and cost by point, and the How we work item now asks for 0.1.27. Tier 2 gains a release in one command, the next release on the releases page.

### Why
You approved D1 on 2026-11-05: build 0.1.27 as F1 alone, from the [releases page](https://claude.ai/artifact/QkUUNvaGtBUZiZVHoCmUr6) and the [effort evidence](https://claude.ai/artifact/8PaMAB8pArBfdY9Qo1rQd5). 45% of your spend ran on Fable and 62% at `xhigh`, and Opus 5.5 at medium matched Fable 5.1 at high on coding for about a fifth of the cost per solved task. Auto mode refused the tag and the release, so you ran them, and `claude plugin update` again moved old worktree installs in d20mob and hireling, so those main installs were set by hand.

### Open Questions Resolved / Added
- Resolved: is effort set per lane as well as the model, and where is it set? -> per job word, one `job` line each in `tiers.conf`, with any other point pinned in the row.
- Added: none.

---

## [2026-11-05] How we work 0.1.26 in d20mob; the main installs on 0.1.26

**Change Type:** `progress`
**Triggered by:** `delivery`
**Items Affected:** What's missing or fragile; Tier 1 item 5; Recommended Sequencing

### What Changed
d20mob's How we work took the stage's model rule and the drawing's link sentence and is stamped 0.1.26 ([d6veteran/d20mob#400](https://github.com/d6veteran/d20mob/pull/400)). hireling's matching pull request, [d6veteran/hireling#65](https://github.com/d6veteran/hireling/pull/65), is open. The main ck, d20mob and hireling installs run ck 0.1.26.

### Why
Both rules were added by hand on one pull request per project, keeping each project's own wording, rather than with `/ck:claude-md`, which only runs when you type it and rebuilds the whole section through a review page. `claude plugin update` again moved old worktree installs in d20mob and hireling instead of the main folders, so those two main installs were set by hand.

### Open Questions Resolved / Added
- Resolved: none.
- Added: none.

---

## [2026-11-05] 0.1.26 shipped: the drawing's link; ck-next on 0.1.26

**Change Type:** `complete`
**Triggered by:** `delivery`
**Items Affected:** Snapshot; Releases; Tier 1 items 1, 3 and 5; Recommended Sequencing; OKR

### What Changed
Releases gains 0.1.26 (the drawing's link, [code-katz/ck#59](https://github.com/code-katz/ck/pull/59)), tagged `v0.1.26`, and ck-next serves it. Stable stays on 0.1.19. Tier 1 item 1, lanes or the small release, moves to 0.1.27. Tier 1 item 5 now covers both rules: d20mob and hireling take How we work 0.1.26 with `/ck:claude-md`.

### Why
In d20mob's drawing lane `[A31-P7-S1] [Kai Opus] The tale, drawn`, the session kept sending pictures of mockup 38 and you had to ask for the HTML link several times. Nothing in ck asked for one: "Drawings first" said only to show the frames early, Kai's skill said to screenshot a mockup before showing it, and a d20mob memory told sessions to send a picture. The rule is now in How we work and in Kai's skill.

### Open Questions Resolved / Added
- Resolved: how does a drawing reach you? -> its page's link, with the picture, in every message that shows or changes it.
- Added: none.

---

## [2026-11-04] 0.1.25 shipped: the stage's model; ck-next on 0.1.25

**Change Type:** `complete`
**Triggered by:** `delivery`
**Items Affected:** Snapshot; Releases; Tier 1 items 1, 3 and 5; Recommended Sequencing; OKR

### What Changed
Releases gains 0.1.25 (the stage's model, [code-katz/ck#57](https://github.com/code-katz/ck/pull/57)), tagged `v0.1.25`, and ck-next serves it. Stable stays on 0.1.19. Tier 1 item 1, lanes or the small release, moves to 0.1.26. Tier 1 gains item 5: put the 0.1.25 bullet into d20mob's and hireling's How we work. `claude plugin update` again updated an old d20mob worktree, so the four main installs were set to 0.1.25 by hand.

### Why
Stage sessions in hireling (since 2026-11-01) and d20mob (since 2026-11-04) opened on a cheaper model than their row's and went straight to work. The stop had lived only in each brief: `plan.py card` writes it, and d20mob's coordinators had written it by habit. hireling's Phase 2 coordinator never did, and d20mob's A31-P6 coordinator dropped it after its context was compacted. Putting the rule in How we work makes it part of every session's `CLAUDE.md`. You want a stage on the wrong model to stop, not to switch itself.

### Open Questions Resolved / Added
- Resolved: what makes a stage on the wrong model stop? → a How we work rule, not the brief alone.
- Added: none.

---

## [2026-11-03] 0.1.21, 0.1.23 and 0.1.24 shipped; lanes tested; ck-next on 0.1.24

**Change Type:** `complete`
**Triggered by:** `delivery`
**Items Affected:** Snapshot; Releases; ck2 features, rows 4, 7 and 17; Tier 1 items 1 and 3; Tier 2 items 1 and 2; Recommended Sequencing; OKR

### What Changed
Releases gains 0.1.21 (short listings and a lighter memory gate, [code-katz/ck#53](https://github.com/code-katz/ck/pull/53)), 0.1.23 (a pull request's own cost, [code-katz/ck#54](https://github.com/code-katz/ck/pull/54)) and 0.1.24 (lane endings, [code-katz/ck#55](https://github.com/code-katz/ck/pull/55)). 0.1.22 was held for lanes and is not released. ck-next serves 0.1.24 and stable stays on 0.1.19. Tier 1 item 1 becomes your call between lanes and the small release, after the lanes test. Item 3 becomes trying all of ck-next in d20mob. Tier 2 gains template changes reaching projects. Outside the repository: the question rule (0.1.14) went into d20mob ([d6veteran/d20mob#365](https://github.com/d6veteran/d20mob/pull/365)) and hireling ([d6veteran/hireling#9](https://github.com/d6veteran/hireling/pull/9)), the finishing rule (0.1.24) went into both ([d6veteran/d20mob#388](https://github.com/d6veteran/d20mob/pull/388), [d6veteran/hireling#24](https://github.com/d6veteran/hireling/pull/24)), and the old team tool was removed, with a copy in `~/claude-team-removed-2026-10-30`.

### Why
0.1.21 came from the lean review. 0.1.23 fixed cost numbers that were right per session but put on the wrong pull request, with 15 of 31 merges off by more than $1. 0.1.24 came from lanes in d20mob naming the next lane and printing the whole pipeline table, which is the coordinator's job. The question rule was missing in d20mob because the template changed after its section was written and nothing carries a change to a project.

### Open Questions Resolved / Added
- Resolved: does a lane suggest the next lane? → no; it names what is left in one line and leaves it to the coordinator.
- Added: lanes or the small release for 0.1.25 (Tier 1 item 1).

---

## [2026-10-30] Compaction at step boundaries evaluated, not built

**Change Type:** `remove`
**Triggered by:** `discovery`
**Items Affected:** Tier 1 item 4; Recommended Sequencing; Open Questions

### What Changed
The feature note "compact context at step boundaries" was evaluated in a session that wrote no ck code ([the evaluation page](https://claude.ai/artifact/WWs1m4WT5aFpFHPP4zrekN)). You approved its verdict: no compaction policy in ck and no release. 0.1.21 had been held for it and is free again. Tier 1 gains a measurement instead: d20mob runs on a 400K auto-compact window from 2026-10-30 to 2026-11-06, and ck and hireling stay on the default. The setting is in d20mob's local settings, which git ignores. Open Questions gains question 4.

### Why
ck cannot trigger a compaction at a step boundary, and compacting after every action cost 45% to 620% more in the evaluation's replay. The 400K window alone is predicted to save $116 to $154 a week in API-equivalent dollars. With idle compaction working as well, the prediction is $193 to $234 a week, or 21% to 25%. The test is not proven yet: nobody has seen the setting reach a worktree session. The paper behind the note was never found, so its claim was not checked.

### Open Questions Resolved / Added
- Resolved: should ck compact at step boundaries → no.
- Added: why does idle compaction never fire in the sessions measured, and should it be reported to Anthropic?

---

## [2026-10-30] 0.1.20: a team per project

**Change Type:** `complete`
**Triggered by:** `delivery`
**Items Affected:** Snapshot; Releases; ck2 features, rows 1 and 4; Tier 1 item 3; Recommended Sequencing; OKR

### What Changed
0.1.20 is added to Releases ([code-katz/ck#51](https://github.com/code-katz/ck/pull/51)), on ck-next, with stable still on `v0.1.19`. Row 1 of the ck2 features table moves from not planned to done, rebuilt on main and re-scoped from the proposal approved on 2026-10-16. Each project's team is the eight core seats (River, Quinn, Akira, Sasha, Kai, Robin, Alex, Morgan) plus the invites and drops in `.claude/ck-team.conf`, and `/ck:do`, `/ck:opportunity`, `/ck:plan` and `/ck:start`'s cards keep to it. A project with no file now casts from the core, not the whole roster. Tier 1 gains trying 0.1.20 in d20mob. Row 4 of the ck2 table pointed at Tier 1 item 4, and lanes are now item 1.

### Why
You chose to build it as the first of the releases 0.1.20 to 0.1.24, and fixed its number at the start. It changed from "Not planned" because a card game should work with Reiner and Tracy and never be offered Noon. 495 checks pass, but no real session has loaded it, so it stays off stable until the four checks pass.

---

## [2026-10-28] 0.1.19 is stable

**Change Type:** `complete`
**Triggered by:** `stakeholder-feedback`
**Items Affected:** Snapshot; Releases; Tier 1 item 2; Recommended Sequencing; OKR

### What Changed
Stable moved from `v0.1.17` to `v0.1.19` ([code-katz/claude-plugins#10](https://github.com/code-katz/claude-plugins/pull/10)), so stable and ck-next serve the same version. Tier 1 item 2 is now trying 0.1.19 by hand, with going back to `v0.1.17` if it fails.

### Why
You chose to promote before trying it: the two releases since 0.1.17 are a shorter `/ck:do` and a new `/ck:cost`, all checks pass, and going back is one pin change.

---

## [2026-10-28] Tier 1 is lanes; the Releases table says which version each channel serves

**Change Type:** `reprioritize`
**Triggered by:** `stakeholder-feedback`
**Items Affected:** Tier 1; Releases; Recommended Sequencing

### What Changed
Tier 1 is now two items: lanes, then trying what is on ck-next and promoting it to stable. The cost script row is gone, because 0.1.19 shipped it; its "done when" folds into the second item. The memory gate test folds into it too. The Releases table's last column is now "Served by", with a line on what stable and ck-next are: stable serves 0.1.17 and ck-next serves 0.1.19, and no channel serves 0.1.18.

### Why
Tier 1 listed a shipped release and two tests as things to ship next, and the table said ck-next served three versions at once.

---

## [2026-10-28] The roadmap brought up to date after 0.1.18 and 0.1.19

**Change Type:** `complete`
**Triggered by:** `delivery`
**Items Affected:** Snapshot; Tier 1 item 2; ck2 features, rows 7 and 17; OKR

### What Changed
The snapshot says main is at 0.1.19, with stable on 0.1.17 and ck-next on 0.1.19, and lists the shorter `/ck:do` and `/ck:cost`. Tier 1 item 2, the `/ck:do` decision, is done, so it becomes trying 0.1.18 and 0.1.19 and promoting them to stable. In the ck2 features table, the cost script (row 7) is done in 0.1.19, and shorter commands (row 17) are done for `/ck:start` and `/ck:do`. The OKR row says which releases are still untried.

### Why
0.1.18 (pull requests 48 and 49) and 0.1.19 (pull request 50) merged on 2026-10-28, and the snapshot, Tier 1 and the ck2 table still described them as coming.

---

## [2026-10-28] 0.1.19: a small cost script

**Change Type:** `add`
**Triggered by:** `planning-session`
**Items Affected:** Releases, Tier 1 item 3, Recommended Sequencing

### What Changed
0.1.19 is added to Releases. `scripts/cost.py` (standard library) reads one session's transcripts, its subagents' and workflow agents' included, and prints "<session name> cost summary": a row per lane (the main session, each subagent by its type, and background, which is what Claude Code's own cost record counts beyond the transcripts) and a column per kind of token, each cell in tokens and dollars. Prices are fetched from Anthropic's pricing page at most once a day and saved in `~/.cache/ck/pricing.md`; a model the page does not list is priced as ?, never $0. Each request is priced on its own, with 5-minute and 1-hour cache writes at their own rates. The total is checked against Claude Code's own figure, and a line says when the two disagree. `/ck:cost` shows the table. Two hooks run the script with no model involved: after each answer, once the session has a pull request, one line with the cost so far; after `gh pr merge`, the table as a comment on the pull request and a line in `~/.claude/ck-cost.jsonl`, which `/ck:cost history` lists. On seven real sessions ck's total was within a few cents of Claude Code's, or the gap was explained.

### Why
To tell whether a release such as the shorter `/ck:start` saved anything, and where the next saving is. Will chose live prices over a typed-in table, since a table goes stale: the pricing page already prices Sonnet 5.5 cache reads at $0.10 per million where Claude Code bills $0.20. He chose the table on the pull request at merge plus a line after each answer, since a session's end has no moment where the chat can show anything, and a table kept in the repository would make parallel sessions conflict.

---

## [2026-10-27] 0.1.18: a shorter /ck:do

**Change Type:** `add`
**Triggered by:** `planning-session`
**Items Affected:** Releases, Tier 1 item 2

### What Changed
0.1.18 is added to Releases. `/ck:do` reads 1,055 words on every run instead of 3,344: `SKILL.md` drops from 2,746 words to 919, and the 598-word roster file gives way to one line per persona printed by the script. Its rare branches (a task for another command, a mockup, a write or check step, a build in place, a change to a returned step, and a failed or stopped step) move to their own files under `skills/do/`, each read only when its case comes up. The builder's rules move to `skills/do/build.md`, which the builder reads. A new `scripts/do.sh` runs the git steps (look, start, the look back with a ready verdict, merge, pull request, discard), and the tests run it in place of checking the skill's wording. Tier 1 item 2 records the choice to shorten rather than remove. The plan no longer prints a rough cost: the guess came from a fixed price table nobody had checked, and Claude Code turned its `$2` and `$6` into words of the task ("a build typo to in") when it was tried in d20mob. What work costs is the cost script's job (Tier 1 item 3). The first 0.1.18 tag, with the cost line, was replaced by this one the same day.

### Why
All of `/ck:do` was read every time it was typed. Removing it would have saved almost no tokens, since a typed-only command costs nothing until it is typed. Rules a script can check, such as whether a build is ready to merge and what to do on a merge conflict, now live in tested code instead of the prompt.

---

## [2026-10-27] Lanes added to Tier 1

**Change Type:** `add`
**Triggered by:** `planning-session`
**Items Affected:** Tier 1 item 4; ck2 features, row 4; Recommended Sequencing; Open Questions

### What Changed
Lanes are Tier 1 item 4, and row 4 of the ck2 features table moves from not planned to planned. A lane is a kind of task (scout, author, builder, writer, reducer, checker, coordinator) with its model, effort and tools set once in one file; a persona only judges and authors. The plan contract stops naming a model, and the author's model is chosen for the job rather than taken from the persona's tier. Lanes cover plan stages as well as `/ck:do`. The sequencing gains a Then line after 0.1.19, and Open Questions gains question 3.

### Why
You decided that a model should suit the task, not the persona. Released ck still sets it by persona (`skills/plan-artifact/SKILL.md`, the Who rule), which is why each d20mob plan row carries a hand ruling. ck2 built lanes, though its author lane still ran on the persona's tier.

### Open Questions Resolved / Added
- Added: is effort set per lane as well as the model, and where is it set?

---

## [2026-10-27] ck2's features listed, with where each stands

**Change Type:** `add`
**Triggered by:** `stakeholder-feedback`
**Items Affected:** a new section, ck2 features

### What Changed
Revision 3's table of ck2's 17 features is carried forward word for word, with a column for where each stands: done, partly done, planned, not planned, or removed, with the release that carries it.

### Why
You wanted the mapping from ck2 to ck kept in the roadmap, so the reason a ck2 feature is or is not in ck can be found later.

---

## [2026-10-27] The roadmap brought up to date after 0.1.14 to 0.1.17

**Change Type:** `complete`
**Triggered by:** `delivery`
**Items Affected:** Snapshot, Releases, Tier 1, Tier 2, Recommended Sequencing

### What Changed
0.1.15 is added to the Releases table, which had skipped it. Stable is on 0.1.17, not 0.1.12. Tier 1 is now trying the memory gate, 0.1.18 (`/ck:do`) and 0.1.19 (a cost script). The proof page tables shipped in 0.1.16, so Tier 2 now holds the lean review's recommendations.

### Why
Four releases in two days left the snapshot, the table and the tiers behind.

---

## [2026-10-27] 0.1.17: /ck:start puts up chips again

**Change Type:** `add`
**Triggered by:** `user-feedback`
**Items Affected:** Releases

### What Changed
0.1.17 is added to Releases. `/ck:start` opens a stage's session with the desktop app's `start_session` tool, as a chip the author clicks, in place of `spawn_task`, which the app no longer has. A fix to a finished stage gets a chip the same way.

### Why
In hireling on 2026-10-27, `/ck:start` found no `spawn_task` and printed blocks to paste. A coordinator on 2026-10-19 had already used `start_session` on its own; this makes every run do it.

---

## [2026-10-27] 0.1.16: a shorter /ck:start

**Change Type:** `add`
**Triggered by:** `planning-session`
**Items Affected:** Releases

### What Changed
0.1.16 is added to Releases. `/ck:start` reads 1,060 words on every run instead of 2,699: its rare branches (fix cards, the board refresh from sessions, merges, running/done/back/save, and the terminal fallback) move to their own files under `skills/start/`, each read only when its case comes up. The review page keeps a `|` inside a code span, or written as `\|`, in its table cell.

### Why
`/ck:start` is the command Will types most in d20mob, and all of it was read every time. The table fix mends rules such as `^(Write|Edit)$` that broke a table on the proof page.

---

## [2026-10-26] 0.1.15: current models

**Change Type:** `add`
**Triggered by:** `planning-session`
**Items Affected:** Tier 1 item 2; Recommended Sequencing

### What Changed
0.1.15 is added to Tier 1. It moves the craft seats from Opus 5 to Opus 5.5 (`claude-opus-5-5`), the execution seats from Sonnet 5 to Sonnet 5.5 (`claude-sonnet-5-5`), and every checker from Haiku 4.5 to Haiku 5.5 (`claude-haiku-5-5`). The judgment seats stay on Fable 5.1. It follows 0.1.14.

### Why
ck's personas and checkers were a model generation behind. The change is ids in `tiers.conf` and the workflows, and the files generated from them.

---

## [2026-10-26] 0.1.14: questions in the message

**Change Type:** `complete`
**Triggered by:** `delivery`
**Items Affected:** Tier 1; Tier 2 item 1; Releases; Open Questions

### What Changed
0.1.14 is released to ck-next. The memory gate ends its proposal with numbered choices and "Reply 1, 2 or 3", in the message itself, and the "How we work" template (0.1.14) says to ask in the message, never in the app's next-step box or its buttons. Tier 1 is now testing 0.1.14 and promoting it to stable; 0.1.13 goes to stable with it. Tier 2 item 1, the short global CLAUDE.md, is removed: it is done, and `~/.claude/CLAUDE.md` is empty. Its open question goes with it.

### Why
The app collapsed the message that held the box, and you could not see the choices. A question in the message is always on screen.

### Open Questions Resolved / Added
- Resolved: where the short global CLAUDE.md lives → nowhere; the global file is empty.

---

## [2026-10-26] Main is 0.1.13 again; ck2's candidates dropped

**Change Type:** `reframe`
**Triggered by:** `strategy-shift`
**Items Affected:** every section

### What Changed
Main now holds exactly ck 0.1.13, merged from `release/0.1`, plus this roadmap and the CI file. Everything main held from 2026-10-12 to 10-17 that was in no release is gone from its files. The ck2 candidates and the table of main's unreleased commits are dropped. Releases are made from main again, and `release/0.1` is retired. Tier 1 is testing 0.1.13 and building 0.1.14.

### Why
You want to iterate on ck release by release. Any ck2 feature you decide to build starts from scratch, so neither ck2's features nor main's leftovers need keeping. With main equal to the current release, the separate release branch has no reason left.

### Open Questions Resolved / Added
- Resolved: which ck2 candidate is next → none; ck2 features are rebuilt from scratch if wanted.
- Resolved: what to do with main's unreleased commits → their files are gone; they stay only in the history.

---

## [2026-10-26] ck2 candidates reviewed

**Change Type:** `reprioritize`
**Triggered by:** `planning-session`
**Items Affected:** Candidates from ck2; Tier 2; Unreleased commits on main

### What Changed
Each ck2 candidate is kept with a tier, or removed with the files on main that hold it.
- Candidate 1, a team per project: kept, Tier 2. Its proposal stays as the design (row 12); its plan is deleted (row 18).
- Candidate 2, `/ck:proof`: removed, because 0.1.13 already makes a proof page for any document. Both proof proposals are deleted (rows 1, 16); row 20 changed the deleted plan. The proof code on main (rows 4, 7, 8, 15) is decided on its own.
- Main's proof code (rows 4, 7, 8, 15): undone, so main's proof page, renderer and skills match 0.1.10 again; the document contract and the stage checks for these commits are deleted. Row 7's fixes and key check are Tier 2 item 5.

### Why
Tidying the roadmap and main after ck2 was abandoned: what is kept is recorded with its priority, and what is not is deleted.

---

## [2026-10-26] Six of main's unreleased commits removed

**Change Type:** `remove`
**Triggered by:** `planning-session`
**Items Affected:** Unreleased commits on main, rows 1, 5, 9, 11, 14, 17, 19

### What Changed
The six commits that match no ck2 candidate are decided. The five plan status commits (rows 5, 11, 14, 17, 19) are removed by deleting the plan they edited, "Any document as a proof", which also takes the plan from row 1. The publish guard (row 9) is deleted with its check. The table gains a Decided column; the other 13 rows are open.

### Why
The plan stopped on 2026-10-17 and still said a stage was running. The guard was dropped from the rewrite on 2026-10-17 (ck is for productivity, not security), and no command calls it.

### Open Questions Resolved / Added
- Resolved: what to do with the commits that match no ck2 candidate → remove what they changed, keep the history.
- Added: the two check files left under `tests/pending/` (P1-S4, P1-S5) wait for stages of the deleted plan.

---

## [2026-10-26] ck2 abandoned; the releases from 0.1.1 to 0.1.13; ck2's candidates and main's unreleased commits

**Change Type:** `snapshot`
**Triggered by:** `delivery`
**Items Affected:** every tier; new tables for releases, ck2 candidates, and main's unreleased commits

### What Changed
ck2 is abandoned. Its 17 features are listed as candidates for releases on `release/0.1`, and main's 20 unreleased commits are listed with the candidate each overlaps. The roadmap had not changed since 2026-09-09. Every item in the old Tier 1 is done: the drills (2026-10-01 to 2026-10-05), the PRD drill, the remaining contracts and scripts, and the marketplace entry. A Releases table lists 0.1.1 to 0.1.13. The snapshot describes the release scheme and the two channels. The old Tier 2 items (`/ck:feature` and the rest, `/ck:map` and `/ck:report`, routines) move to Tier 3. The new Tier 1 is testing 0.1.13, picking 0.1.14 from the ck2 candidates, and sorting main's unreleased commits.

### Why
You decided on 2026-10-26 to abandon ck2: releases since 0.1.10 grow on `release/0.1`, and ck2's ideas come back only as releases there. Since 2026-10-17 the aim is ongoing work in an active project, so the phase-two pipeline commands wait.

### Open Questions Resolved / Added
- Folded in: the two Clare checks and the manual-mode question now sit under question 3.
- Added: which ck2 candidate is 0.1.14; what happens to the ck2 repository; where the short global CLAUDE.md lives; whether the install drill on Clare's machine is still wanted.

---

## [2026-09-09] First roadmap, from the phase-one PRD

### What Changed
Created with the skeleton commit.

### Why
The PRD's §10 phasing, translated into the roadmap skill's tiers.

### Open Questions Resolved / Added
Added the two Clare checks and the manual-mode consent question.

### Change Types
- [x] New opportunity added

### Triggered By
The `ck` repository's first commit.
