# Releases

Every version of ck, newest first. Pick a version to read what it added. For what ck does as a whole, see the [README](README.md#what-ck-does-today).

ck reaches projects from two places. **Stable** is the `code-katz` marketplace on GitHub: a project that installs ck the normal way gets the version it points to, and it moves only after a release is tried. **ck-next** is a test marketplace on Will's Mac (`~/development/ck-next`): d20mob, hireling and the ck folder use it, so they get each release first. Each points to one version at a time.

| Version | Date | What it added |
|---|---|---|
| [0.1.49](#0149) | 2026-12-01 | Lettered stages in a plan |
| [0.1.48](#0148) | 2026-11-28 | Tasks, test cases and issue forms |
| [0.1.47](#0147) | 2026-11-25 | Sable joins the roster |
| [0.1.46](#0146) | 2026-11-19 | Verify a chosen group of bugs |
| [0.1.45](#0145) | 2026-11-19 | Robin's card loop |
| [0.1.44](#0144) | 2026-11-16 | No separate release log |
| [0.1.43](#0143) | 2026-11-15 | Item plans number on from the release plan |
| [0.1.42](#0142) | 2026-11-15 | Not done while its sessions run |
| [0.1.41](#0141) | 2026-11-14 | Worktrees use the project's team |
| [0.1.40](#0140) | 2026-11-14 | The plan's page stays current |
| [0.1.39](#0139) | 2026-11-14 | Fixes from the regression review |
| [0.1.38](#0138) | 2026-11-14 | Checks that cost |
| [0.1.37](#0137) | 2026-11-14 | File a tester's report as an issue |
| [0.1.36](#0136) | 2026-11-13 | Every release checked in your projects |
| [0.1.35](#0135) | 2026-11-13 | Iris welcomes AI art |
| [0.1.34](#0134) | 2026-11-13 | Model names may be written down |
| [0.1.33](#0133) | 2026-11-13 | Every session loads the current ck |
| [0.1.32](#0132) | 2026-11-09 | Fable 5.2 for the judgment seats |
| [0.1.31](#0131) | 2026-11-09 | One link for every page |
| [0.1.30](#0130) | 2026-11-09 | Model in the title, phases that carry on |
| [0.1.29](#0129) | 2026-11-07 | Every page names its project |
| [0.1.28](#0128) | 2026-11-06 | Two endings for every message |
| [0.1.27](#0127) | 2026-11-05 | The model and effort follow the job |
| [0.1.26](#0126) | 2026-11-05 | The drawing's link |
| [0.1.25](#0125) | 2026-11-04 | A stage on the wrong model stops |
| [0.1.24](#0124) | 2026-11-03 | A lane ends with its own work |
| [0.1.23](#0123) | 2026-11-03 | A pull request's own cost |
| [0.1.22](#0122) | Not released | Lanes, held and not released |
| [0.1.21](#0121) | 2026-10-30 | Shorter listings, a lighter memory gate |
| [0.1.20](#0120) | 2026-10-30 | A team per project |
| [0.1.19](#0119) | 2026-10-28 | See what a session costs |
| [0.1.18](#0118) | 2026-10-27 | A shorter /ck:do with no cost guess |
| [0.1.17](#0117) | 2026-10-27 | Start chips are back |
| [0.1.16](#0116) | 2026-10-27 | A shorter /ck:start |
| [0.1.15](#0115) | 2026-10-26 | Current Claude models |
| [0.1.14](#0114) | 2026-10-26 | Questions asked in the message |
| [0.1.13](#0113) | 2026-10-26 | The memory gate |
| [0.1.12](#0112) | 2026-10-26 | A project CLAUDE.md from ck's template |
| [0.1.11](#0111) | 2026-10-19 | A question rule at session start |
| [0.1.10](#0110) | 2026-10-12 | The quick path and the staged build |
| [0.1.9](#019) | 2026-10-07 | The whole pipeline as a table |
| [0.1.8](#018) | 2026-10-07 | Resume fixes and a cheaper trim |
| [0.1.7](#017) | 2026-10-07 | A stopped run restarts at a named stage |
| [0.1.6](#016) | 2026-10-05 | Team, roadmap and market research as skills |
| [0.1.5](#015) | 2026-10-05 | The PRD panel is opt-in |
| [0.1.4](#014) | 2026-10-05 | Length rules first in a draft |
| [0.1.3](#013) | 2026-10-04 | /ck:brief owns its run and review |
| [0.1.2](#012) | 2026-10-03 | A direct /ck:brief reads earlier work |
| [0.1.1](#011) | 2026-10-03 | The review loop asks before it changes |
| [0.1.0](#010) | 2026-09-09 | The first version |

## 0.1.49

**Lettered stages in a plan** · 2026-12-01

**What you get**

- A stage can be added between two others without renumbering the plan: `P32-S7b` sits between `S7` and `S8`.
- Every plan command (`find`, `card`, `set`, `rows`, `ready`, `check`) accepts a lettered stage, so `/ck:start` opens its card like any other.

**Why:** d20mob's plan gained lettered stages, and the plan tool answered "no stage" for them, so their cards could not be opened.

**Pull request:** [#122](https://github.com/code-katz/ck/pull/122)  
**Tag:** [v0.1.49](https://github.com/code-katz/ck/releases/tag/v0.1.49)  
**Served by:** ck-next

[Back to the list](#releases)

## 0.1.48

**Tasks, test cases and issue forms** · 2026-11-28

**What you get**

- `/ck:issue` sorts a report into a bug, a feature or a task (work someone must do, such as an audit or a clean-up). Your own words win, and when it cannot tell it asks only "Bug, feature or task?".
- Every bug carries a Test case: the card rows that caught it, or `none`.
- `/ck:issue` never sets the `to verify` or `verified` labels; only `/ck:cards` moves them. A merged fix labels `to verify` only a bug that names rows.
- `/ck:issue templates` sets up a repository's bug, feature and task forms, adds a Test case box to a bug form that lacks one, and makes the two labels. It shows every change first and writes only on `write`.

**Why:** d20mob had tasks filed under the feature form, because no task form existed.

**Pull request:** [#119](https://github.com/code-katz/ck/pull/119)  
**Tag:** [v0.1.48](https://github.com/code-katz/ck/releases/tag/v0.1.48)  
**Served by:** stable

[Back to the list](#releases)

## 0.1.47

**Sable joins the roster** · 2026-11-25

**What you get**

- Sable, a miniature painting advisor, with a `/ck:sable` command and a `ck:sable` subagent.
- She knows what each paint and product does, which products stand in for each other across brands, which technique fits each step of a recipe, and what separates painting styles.
- She joins a project's team only when invited with `/ck:team invite sable`.

**Pull request:** [#117](https://github.com/code-katz/ck/pull/117)  
**Tag:** [v0.1.47](https://github.com/code-katz/ck/releases/tag/v0.1.47)  
**Served by:** stable and ck-next

[Back to the list](#releases)

## 0.1.46

**Verify a chosen group of bugs** · 2026-11-19

**What you get**

- `/ck:cards verify` takes a group after "verify": issue numbers, epics, or a file of issue numbers, mixed freely. It lists only that group's closed, unchecked bugs, and shows each one with no card row as "no card".
- A bug's card row is read from its Test Case issue field first, then its `Test case:` line, and nowhere else.
- `/ck:issue` fills in the Test Case field when the project has one.

**Why:** The first real use of 0.1.45 was re-checking the bugs of one d20mob epic, and the command could only take every unchecked bug in the project.

**Pull request:** [#115](https://github.com/code-katz/ck/pull/115)  
**Tag:** [v0.1.46](https://github.com/code-katz/ck/releases/tag/v0.1.46)  
**Served by:** stable and ck-next

[Back to the list](#releases)

## 0.1.45

**Robin's card loop** · 2026-11-19

**What you get**

- `/ck:cards`: Robin runs a project's test cards, all of them or the ones named.
- `/ck:cards verify` re-runs only the cards behind fixed bugs, then marks each bug verified or re-opens it.
- A bug's state is kept in two labels, `to verify` and `verified`, and a merged fix sets `to verify` on your Mac.
- A run's bugs are shown on one bug list page.

**Why:** You re-ran the cards behind closed bugs and re-opened the unfixed ones by hand, about six messages and a hand-written brief each time.

**Pull request:** [#113](https://github.com/code-katz/ck/pull/113)  
**Tag:** [v0.1.45](https://github.com/code-katz/ck/releases/tag/v0.1.45)

[Back to the list](#releases)

## 0.1.44

**No separate release log** · 2026-11-16

**What you get**

- ck no longer reads or writes a separate release log (the devlog). Its rules, its release steps and its commands drop it.
- The old log stays as closed history, ending at 0.1.43.

**Pull request:** [#100](https://github.com/code-katz/ck/pull/100)  
**Tag:** [v0.1.44](https://github.com/code-katz/ck/releases/tag/v0.1.44)

[Back to the list](#releases)

## 0.1.43

**Item plans number on from the release plan** · 2026-11-15

**What you get**

- A new item plan's phases carry on after the release plan, `docs/build-plan.md`, instead of starting again at Phase 1.

**Why:** `docs/build-plan.md` is the plan `/ck:plan` itself writes, so any project on ck's normal path would have met the fault, as hireling did.

**Pull request:** [#96](https://github.com/code-katz/ck/pull/96)  
**Tag:** [v0.1.43](https://github.com/code-katz/ck/releases/tag/v0.1.43)  
**Served by:** stable and ck-next

[Back to the list](#releases)

## 0.1.42

**Not done while its sessions run** · 2026-11-15

**What you get**

- A session that started others counts them as work still left, and ends with "Wait for Akira's report" or the like while one is still working or waiting.
- It says "This session can be closed." only when every session it started has merged or stopped.
- This is How we work 0.1.42.

**Why:** A controller session said it could be closed while an Akira session it had started was still running.

**Pull request:** [#92](https://github.com/code-katz/ck/pull/92)  
**Tag:** [v0.1.42](https://github.com/code-katz/ck/releases/tag/v0.1.42)

[Back to the list](#releases)

## 0.1.41

**Worktrees use the project's team** · 2026-11-14

**What you get**

- A session in a worktree reads the main folder's team file when the worktree has none of its own, so projects that keep `.claude/` out of git get their team in every worktree.
- A worktree with its own team file is unchanged.

**Why:** The regression review found d20mob's team missing in its worktrees.

**Pull request:** [#91](https://github.com/code-katz/ck/pull/91)  
**Tag:** [v0.1.41](https://github.com/code-katz/ck/releases/tag/v0.1.41)

[Back to the list](#releases)

## 0.1.40

**The plan's page stays current** · 2026-11-14

**What you get**

- The plan's review page is the board: each time `/ck:start` changes a stage's state, it rebuilds the page and republishes it to the same link, marked with its revision and time.
- The chat shows that link and the cards instead of a table, so one bookmarked page always shows every phase as it stands.
- `/ck:plan` writes the page's link into the plan once it is first published.

**Why:** You chose on 2026-11-14 that a plan's page should refresh every time a stage's state changes, so nothing is updated by hand.

**Pull request:** [#90](https://github.com/code-katz/ck/pull/90)  
**Tag:** [v0.1.40](https://github.com/code-katz/ck/releases/tag/v0.1.40)

[Back to the list](#releases)

## 0.1.39

**Fixes from the regression review** · 2026-11-14

**What you get**

- Lanes and stage cards end with what is left and the words for the first step, or "This session can be closed.".
- A review page that cannot be published opens in Chrome instead of giving a file path.
- Lists of steps name each step's persona, model and effort (How we work 0.1.39).
- A guard stops the newest How we work from bringing back wording from an older one.

**Why:** A review of 0.1.19 to 0.1.36 for regressions found 16, and you chose to fix the ck-only ones first.

**Pull request:** [#89](https://github.com/code-katz/ck/pull/89)  
**Tag:** [v0.1.39](https://github.com/code-katz/ck/releases/tag/v0.1.39)

[Back to the list](#releases)

## 0.1.38

**Checks that cost** · 2026-11-14

**What you get**

- A new How we work rule keeps a project's hosted checks cheap: a change is checked once, for its pull request and for `main`; a newer push stops the older run; a change only to records and plan files runs no tests; short checks share one job.
- A project picks up the rule the next time `/ck:claude-md` runs in it, and only if it has hosted checks.
- Alex's First Principle gains a line on what checks cost.

**Why:** You measured about 18,300 billed Actions minutes in 14 days across d20mob and hireling.

**Pull request:** [#86](https://github.com/code-katz/ck/pull/86)  
**Tag:** [v0.1.38](https://github.com/code-katz/ck/releases/tag/v0.1.38)

[Back to the list](#releases)

## 0.1.37

**File a tester's report as an issue** · 2026-11-14

**What you get**

- `/ck:issue <report>` turns a tester's report into one GitHub issue under the repository's own form and labels.
- A report about an issue already filed becomes a comment on it instead of a second issue.
- It drafts first, shows the draft in the chat, takes your changes, and files only on `file`.

**Why:** d20mob's bug sweep asked for a command that files a tester's report, and you had it made for any repository.

**Pull request:** [#85](https://github.com/code-katz/ck/pull/85)  
**Tag:** [v0.1.37](https://github.com/code-katz/ck/releases/tag/v0.1.37)

[Back to the list](#releases)

## 0.1.36

**Every release checked in your projects** · 2026-11-13

**What you get**

- A release now counts as done only after a fresh session in ck, d20mob and hireling loads it.
- The changed command is also run in a d20mob worktree on real material, and both results go in the pull request.
- The release steps are written down for the first time, in `RELEASING.md`.

**Why:** 0.1.30 to 0.1.32 were each called fixed after a check only in the ck folder, and none ran in d20mob or hireling.

**Pull request:** [#82](https://github.com/code-katz/ck/pull/82)  
**Tag:** [v0.1.36](https://github.com/code-katz/ck/releases/tag/v0.1.36)

[Back to the list](#releases)

## 0.1.35

**Iris welcomes AI art** · 2026-11-13

**What you get**

- Iris no longer warns projects off AI art or asks for license checks on it.
- Each generated picture gets one credit line in `assets/MANIFEST.md` (the tool, the model, the prompt and the date), used as its public credit where it is published.

**Why:** You embrace AI art and credit the model instead.

**Pull request:** [#83](https://github.com/code-katz/ck/pull/83)  
**Tag:** [v0.1.35](https://github.com/code-katz/ck/releases/tag/v0.1.35)

[Back to the list](#releases)

## 0.1.34

**Model names may be written down** · 2026-11-13

**What you get**

- How we work 0.1.34 drops the rule against naming an AI model in a commit, pull request or file.

**Why:** A d20mob session obeyed the rule and replaced the model names in a ck panel memo with "model 1/2/3", which left the memo useless.

**Pull request:** [#81](https://github.com/code-katz/ck/pull/81)  
**Tag:** [v0.1.34](https://github.com/code-katz/ck/releases/tag/v0.1.34)

[Back to the list](#releases)

## 0.1.33

**Every session loads the current ck** · 2026-11-13

**What you get**

- One command puts every ck install record on the same version, so a project's sessions, worktrees included, all load the release.
- A session that loads an older ck than its main folder's says so in one sentence at start.
- Session names always carry the model and effort, never the old job word.

**Why:** d20mob and hireling sessions had loaded 0.1.29 since 2026-11-07, because an old worktree's install record was read first, so their chips read `[River write]`.

**Pull request:** [#80](https://github.com/code-katz/ck/pull/80)  
**Tag:** [v0.1.33](https://github.com/code-katz/ck/releases/tag/v0.1.33)

[Back to the list](#releases)

## 0.1.32

**Fable 5.2 for the judgment seats** · 2026-11-09

**What you get**

- The six judgment seats (River, Akira, Morgan, Sage, Jordan, Reiner) run on Fable 5.2 instead of Fable 5.1.
- A stage pinned to Fable now opens on 5.2.
- Fable 5.2 costs $8 in and $40 out per million tokens, against $10 and $50, with the same context, output and effort range.
- `/ck:cost` already prices Fable 5.2.

**Pull request:** [#76](https://github.com/code-katz/ck/pull/76)  
**Tag:** [v0.1.32](https://github.com/code-katz/ck/releases/tag/v0.1.32)

[Back to the list](#releases)

## 0.1.31

**One link for every page** · 2026-11-09

**What you get**

- Every page a session shows you comes with one `claude.ai` link that opens in your browser, never a `file:///` link or an address to paste.
- The page's pictures are published with it.
- When a page cannot be published (it has to be served while it runs, publishing is refused, or a file is over 15 MB), the session opens it in Chrome itself and says so.
- Kai and the `/ck:do` drawing step follow the same rule.
- How we work 0.1.31 carries the rule.

**Why:** Sessions gave `file:///` links that do not open in Chrome from the Code tab, while `/ck:do` published its pages, so you chose one rule for every page.

**Pull request:** [#74](https://github.com/code-katz/ck/pull/74)  
**Tag:** [v0.1.31](https://github.com/code-katz/ck/releases/tag/v0.1.31)

[Back to the list](#releases)

## 0.1.30

**Model in the title, phases that carry on** · 2026-11-09

**What you get**

- A stage's session title names its model and effort, such as `[R1-P9-S5] [Robin Opus medium]`.
- A stage's session is opened only through `/ck:start`, from its card, and checks itself against its title.
- The plans for one item share one phase count, so a plan asked for as Phase 9 starts at Phase 9, not Phase 1.
- `/ck:plan` works out the phase a new plan starts at by itself.
- How we work 0.1.30 carries the new title.

**Why:** Three d20mob sessions opened without the model in their titles, because the coordinator wrote them itself instead of running `/ck:start`, and a plan asked for as Phase 9 was drafted as Phase 1.

**Pull request:** [#72](https://github.com/code-katz/ck/pull/72)  
**Tag:** [v0.1.30](https://github.com/code-katz/ck/releases/tag/v0.1.30)

[Back to the list](#releases)

## 0.1.29

**Every page names its project** · 2026-11-07

**What you get**

- Review pages, galleries and `/ck:do` mockups show the project's name in their title and banner line, such as "d20mob · review page".
- The name comes from the project itself, so a page built in a session's own copy of the project still names it.
- `--project` sets another name when you want one.

**Why:** A d20mob plan page was titled "Phase 9, the ten: staged plan" under "Code Katz · review page", so nothing on it said d20mob.

**Pull request:** [#68](https://github.com/code-katz/ck/pull/68)  
**Tag:** [v0.1.29](https://github.com/code-katz/ck/releases/tag/v0.1.29)

[Back to the list](#releases)

## 0.1.28

**Two endings for every message** · 2026-11-06

**What you get**

- Every message ends one of two ways: with what is left in the session and the exact words for the first step ("Say merge 95"), or with "This session can be closed."
- A session never says "nothing is needed" while a merge, a "log it" or a branch deletion is still waiting.
- An answer to "where do things stand" ends the same way.
- How we work 0.1.28 carries the rule.

**Why:** A hireling session said nothing was needed, then, when asked, said the merge of pull request 95 was still waiting; ck's own template had told sessions to say so since 0.1.12.

**Pull request:** [#64](https://github.com/code-katz/ck/pull/64)  
**Tag:** [v0.1.28](https://github.com/code-katz/ck/releases/tag/v0.1.28)

[Back to the list](#releases)

## 0.1.27

**The model and effort follow the job** · 2026-11-05

**What you get**

- Each stage in a plan names its job, and the job sets the Claude model and effort it runs on: design on Opus at high; build, review and write on Opus at medium; edit on Sonnet at medium.
- A stage can be pinned to any other model and effort, such as `Akira, design, Fable high`.
- A stage's session checks its own model and effort and stops if it is on the wrong one.
- `/ck:cost` shows what each pull request cost by model and effort.
- Older plans keep working with no change.

**Why:** 45% of spend ran on the costliest model, and Opus at medium matched it on coding for about a fifth of the cost per solved task.

**Pull request:** [#62](https://github.com/code-katz/ck/pull/62)  
**Tag:** [v0.1.27](https://github.com/code-katz/ck/releases/tag/v0.1.27)

[Back to the list](#releases)

## 0.1.26

**The drawing's link** · 2026-11-05

**What you get**

- Every message that shows or changes a drawing gives the page's link with the picture, without being asked.
- Kai's mockup checks follow the same rule.
- How we work 0.1.26 carries the rule.

**Why:** In a d20mob drawing lane the session kept sending pictures of a mockup, and you had to ask for the link several times.

**Pull request:** [#59](https://github.com/code-katz/ck/pull/59)  
**Tag:** [v0.1.26](https://github.com/code-katz/ck/releases/tag/v0.1.26)

[Back to the list](#releases)

## 0.1.25

**A stage on the wrong model stops** · 2026-11-04

**What you get**

- A stage's session checks its own model before anything else, whoever wrote its brief.
- On the wrong model it does no work, says which model to pick, and stops. It does not switch itself.
- The rule is in How we work 0.1.25, so it sits in the project's `CLAUDE.md` and no brief can leave it out.

**Why:** Stage sessions in hireling and d20mob opened on a cheaper model than planned and went straight to work, because the stop lived only in briefs, and some coordinators left it out.

**Pull request:** [#57](https://github.com/code-katz/ck/pull/57)  
**Tag:** [v0.1.25](https://github.com/code-katz/ck/releases/tag/v0.1.25)

[Back to the list](#releases)

## 0.1.24

**A lane ends with its own work** · 2026-11-03

**What you get**

- A lane (a session titled `[id] ...`) ends with its own finished sentence: no pipeline table, no next lane, no next command to run.
- Naming what comes next is left to the coordinator.
- Outside a lane nothing changes.
- How we work 0.1.24 carries the rule.

**Why:** Lanes in d20mob named the next lane and printed the whole pipeline table, which is the coordinator's job.

**Pull request:** [#55](https://github.com/code-katz/ck/pull/55)  
**Tag:** [v0.1.24](https://github.com/code-katz/ck/releases/tag/v0.1.24)

[Back to the list](#releases)

## 0.1.23

**A pull request's own cost** · 2026-11-03

**What you get**

- A pull request is charged what the sessions that worked on its branch spent since their previous merge. A session that only merged it is shown apart.
- The cost lands on the right pull request, even when the merge names another repository, and no longer on an old or merely mentioned one.
- After a merge, one line in the session gives the cost.
- `/ck:cost history` lists each pull request's cost, with coordination apart, and `/ck:cost` shows the session it is typed in.
- Each cost record notes the ck version, for comparing releases later.

**Why:** Costs were right per session but put on the wrong pull request, and in a replay of 31 merges, 15 were off by more than $1.

**Pull request:** [#54](https://github.com/code-katz/ck/pull/54)  
**Tag:** [v0.1.23](https://github.com/code-katz/ck/releases/tag/v0.1.23)

[Back to the list](#releases)

## 0.1.22

**Lanes, held and not released** · not released

**What you get**

- This number was held for lanes: a model and effort set by the kind of task rather than by the persona.
- Lanes did not ship. 0.1.23 shipped ahead of it at your choice, and 0.1.27 took the smaller route, setting the model and effort by each stage's job.

[Back to the list](#releases)

## 0.1.21

**Shorter listings, a lighter memory gate** · 2026-10-30

**What you get**

- Every session starts about 2,700 tokens lighter: each workflow, skill and agent describes itself in one short line.
- Each memory-gate run reads about 3,200 tokens less, because its sorting rules and the `CLAUDE.md` steps are read only when needed.

**Pull request:** [#53](https://github.com/code-katz/ck/pull/53)  
**Tag:** [v0.1.21](https://github.com/code-katz/ck/releases/tag/v0.1.21)

[Back to the list](#releases)

## 0.1.20

**A team per project** · 2026-10-30

**What you get**

- Each project has its own team: the eight core members (River, Quinn, Akira, Sasha, Kai, Robin, Alex, Morgan) plus anyone you invite.
- `/ck:team show`, `/ck:team invite` and `/ck:team drop` see and change it.
- Each session opens with one paragraph naming the team.
- `/ck:do`, `/ck:opportunity`, `/ck:plan` and `/ck:start` cast only from the team. A plan row owned by someone off the team is noted and gets no card.
- A project with no team set casts from the core eight.

**Why:** A project should cast only the members who fit it: a card game wants Reiner and Tracy, never Noon.

**Pull request:** [#51](https://github.com/code-katz/ck/pull/51)  
**Tag:** [v0.1.20](https://github.com/code-katz/ck/releases/tag/v0.1.20)

[Back to the list](#releases)

## 0.1.19

**See what a session costs** · 2026-10-28

**What you get**

- `/ck:cost` shows a session's tokens and dollars, by lane (the main session, each helper agent, and background) and by kind of token.
- Prices come from Anthropic's pricing page, checked at most once a day. A model the page does not list shows as ?, never $0.
- Once a session has a pull request, a line after each answer gives the cost so far.
- At merge, the table is posted on the pull request and logged, and `/ck:cost history` lists those records.

**Why:** To tell whether a release such as the shorter `/ck:start` saved anything, and where the next saving is.

**Pull request:** [#50](https://github.com/code-katz/ck/pull/50)  
**Tag:** [v0.1.19](https://github.com/code-katz/ck/releases/tag/v0.1.19)

[Back to the list](#releases)

## 0.1.18

**A shorter /ck:do with no cost guess** · 2026-10-27

**What you get**

- `/ck:do` reads 1,055 words each time you type it instead of 3,344. Its rare cases, such as a mockup or a failed step, are read only when they come up.
- The git steps of a `/ck:do` job (start, check it is ready to merge, merge, pull request, discard) are done by a tested script instead of by Claude following the command's wording.
- The plan no longer shows a rough cost. What work costs is left to the cost script.

**Why:** All of `/ck:do` was read every time it was typed, and its cost guess came from a price table nobody had checked.

**Pull request:** [#49](https://github.com/code-katz/ck/pull/49)  
**Tag:** [v0.1.18](https://github.com/code-katz/ck/releases/tag/v0.1.18)

[Back to the list](#releases)

## 0.1.17

**Start chips are back** · 2026-10-27

**What you get**

- `/ck:start` opens a stage's session as a chip you click, in its own worktree, on the model the plan gives that stage.
- A fix to a finished stage gets a chip the same way.

**Why:** The desktop app no longer had the tool `/ck:start` used, so it had fallen back to printing blocks to paste.

**Pull request:** [#46](https://github.com/code-katz/ck/pull/46)  
**Tag:** [v0.1.17](https://github.com/code-katz/ck/releases/tag/v0.1.17)

[Back to the list](#releases)

## 0.1.16

**A shorter /ck:start** · 2026-10-27

**What you get**

- `/ck:start` reads less than half as much on each run. Its rare cases (fix cards, refreshing the board, merges, the terminal fallback) are read only when they come up, and it works as before.
- On a review page, a `|` inside code, such as `^(Write|Edit)$`, stays in its table cell instead of breaking the table.

**Why:** `/ck:start` is the command typed most in d20mob, and all of it was read every time.

**Pull request:** [#45](https://github.com/code-katz/ck/pull/45)  
**Tag:** [v0.1.16](https://github.com/code-katz/ck/releases/tag/v0.1.16)

[Back to the list](#releases)

## 0.1.15

**Current Claude models** · 2026-10-26

**What you get**

- The craft personas run on Opus 5.5 and the execution personas on Sonnet 5.5.
- Every checker runs on Haiku 5.5.
- The judgment personas stay on Fable 5.1.

**Why:** ck's personas and checkers were a model generation behind.

**Pull request:** [#44](https://github.com/code-katz/ck/pull/44)  
**Tag:** [v0.1.15](https://github.com/code-katz/ck/releases/tag/v0.1.15)

[Back to the list](#releases)

## 0.1.14

**Questions asked in the message** · 2026-10-26

**What you get**

- The memory gate asks in the message itself: numbered choices (1 save to memory, 2 add to CLAUDE.md, 3 don't save), the one it recommends and why, and "Reply 1, 2 or 3."
- The "How we work" template that `/ck:claude-md` writes says to ask in the message, never in the app's next-step box or its buttons.

**Why:** The app collapsed the message that held the box, so the choices could not be seen.

**Pull request:** [#43](https://github.com/code-katz/ck/pull/43)  
**Tag:** [v0.1.14](https://github.com/code-katz/ck/releases/tag/v0.1.14)

[Back to the list](#releases)

## 0.1.13

**The memory gate** · 2026-10-26

**What you get**

- Before a session saves anything to memory, it shows you a proposal: the full text, whether it belongs in memory or in CLAUDE.md and why, and any line it repeats or contradicts.
- Claude Code asks you before any write to a memory folder.
- Picking CLAUDE.md writes the line at once, on its own branch with a draft pull request.

**Pull request:** [#40](https://github.com/code-katz/ck/pull/40)  
**Tag:** [v0.1.13](https://github.com/code-katz/ck/releases/tag/v0.1.13)

[Back to the list](#releases)

## 0.1.12

**A project CLAUDE.md from ck's template** · 2026-10-26

**What you get**

- `/ck:claude-md` writes or updates the "How we work" section of a project's CLAUDE.md, tailored to the project, and leaves the rest of the file alone.
- It sorts your memory into keep, retire or move, shows the section on a review page, and writes it only when you approve, on a branch with a draft pull request.
- It runs only when you type it.
- The 0.1.11 question rule at session start is taken out.

**Pull request:** [#39](https://github.com/code-katz/ck/pull/39)  
**Tag:** [v0.1.12](https://github.com/code-katz/ck/releases/tag/v0.1.12)

[Back to the list](#releases)

## 0.1.11

**A question rule at session start** · 2026-10-19

**What you get**

- Every session starts with a rule for asking you questions: say what is being decided and why it came up, give each choice with its outcome and trade-off, and end with the recommended choice and why.
- The decision goes in the app's next-step box with an approve or discuss button.

**Pull request:** [#38](https://github.com/code-katz/ck/pull/38)  
**Tag:** [v0.1.11](https://github.com/code-katz/ck/releases/tag/v0.1.11)  
**Note:** Reverted in 0.1.12, not coming back

[Back to the list](#releases)

## 0.1.10

**The quick path and the staged build** · 2026-10-12

**What you get**

- `/ck:do <task>`: a quick job done in the chat. A few-line plan, your "go", the right team members at work, and the build on its own branch until you say merge. No documents, no review pages.
- `/ck:plan`: a staged plan for bigger work. Each stage is one job with one owner, shown on a page you review and approve.
- `/ck:start`: offers a card for each stage that is ready, and you click to start it. It also brings the plan's state up to date from the sessions and their pull requests.
- `/ck:next` now ends at the build plan.

**Pull request:** [#25](https://github.com/code-katz/ck/pull/25)  
**Tag:** [v0.1.10](https://github.com/code-katz/ck/releases/tag/v0.1.10)

[Back to the list](#releases)

## 0.1.9

**The whole pipeline as a table** · 2026-10-07

**What you get**

- `/ck:next` shows one row per step: what it does, the document it writes, and where your project stands (running, in review, stopped partway, done, next, skipped, not started), then the one next action.
- Every pipeline command ends with the same table instead of sending you to `/ck:next`.
- A line under the table says there is no go-to-market step yet.

**Served:** from `main`, with no tag

[Back to the list](#releases)

## 0.1.8

**Resume fixes and a cheaper trim** · 2026-10-07

**What you get**

- On a Mac, a stopped `/ck:brand-guide` or `/ck:design` sees the work it already finished, instead of running a finished stage again.
- A finished document with no run record goes straight to its review instead of being drafted again, and `/ck:design` for one feature no longer picks up another feature's run.
- `/ck:architecture --panel` runs the panel only when you ask for it, like `/ck:prd`.
- Review pages draw Mermaid diagrams.
- An over-long draft is trimmed by a plain editor on Sonnet at low effort instead of by its author on Fable, and a roadmap is capped at 2,500 words.

**Pull requests:** [#21](https://github.com/code-katz/ck/pull/21), [#22](https://github.com/code-katz/ck/pull/22), [#23](https://github.com/code-katz/ck/pull/23)  
**Served:** from `main`, with no tag

[Back to the list](#releases)

## 0.1.7

**A stopped run restarts at a named stage** · 2026-10-07

**What you get**

- `/ck:market-research` no longer fails when Toni writes a note beside her plan; it stops only when the plan has no questions. `/ck:roadmap` gets the same fix.
- A stopped run can be started again at a named stage: `/ck:market-research` at research, `/ck:opportunity` at sections, and `/ck:prd` or `/ck:architecture` at synthesize.

**Why:** A real `/ck:market-research` on 0.1.6 threw away a good plan as a stop, and the documented way to continue failed every time.

**Pull requests:** [#21](https://github.com/code-katz/ck/pull/21), [#22](https://github.com/code-katz/ck/pull/22), [#23](https://github.com/code-katz/ck/pull/23)  
**Served:** from `main`, with no tag

[Back to the list](#releases)

## 0.1.6

**Team, roadmap and market research as skills** · 2026-10-05

**What you get**

- `/ck:team`, `/ck:roadmap` and `/ck:market-research` each own their run and their review page, like `/ck:brief`, even when typed directly.
- Every checker counts the words before judging a document's length.
- Team nominees read less: River's nomination and the brief, and a PRD requirement only when a responsibility names it.
- The brand and design gallery checks work again.

**Why:** The first real `/ck:team` cost $10.85 against $6.29 on the test project; its checker passed a 2,685-word document against a 2,500 cap by guessing, and nobody owned the review.

**Pull request:** [#20](https://github.com/code-katz/ck/pull/20)  
**Served:** from `main`, with no tag

[Back to the list](#releases)

## 0.1.5

**The PRD panel is opt-in** · 2026-10-05

**What you get**

- `/ck:prd` runs the three-lens panel and River's rewrite only with `--panel`. Without it, the draft is checked, River adds the premortem, and the review follows.
- `/ck:panel` still challenges a finished document.
- Finishing a PRD or opportunity analysis runs no agent when the review changed nothing; when it did, only the passages concerned are edited.

**Why:** Drill 23's finish step cost $2.02 to change one line.

**Pull request:** [#19](https://github.com/code-katz/ck/pull/19)  
**Served:** from `main`, with no tag

[Back to the list](#releases)

## 0.1.4

**Length rules first in a draft** · 2026-10-05

**What you get**

- A PRD or architecture draft is told its length first: about 2,500 words, never over 3,000.
- The rewrite after the panel may not be longer than the draft it replaces.
- The trim is told the word count and how much to cut, and the checker counts the words before judging length.
- Every persona describes the roster instead of counting it.

**Why:** The first real `/ck:prd` cost $13.90 against the $8 accepted, and three of River's five passes were about length.

**Pull request:** [#18](https://github.com/code-katz/ck/pull/18)  
**Served:** from `main`, with no tag

[Back to the list](#releases)

## 0.1.3

**/ck:brief owns its run and review** · 2026-10-04

**What you get**

- A `/ck:brief` you type directly starts a proper run and ends on a review page, like `/ck:opportunity`.
- The brief is checked after every revision, and River is told the length first: about 1,000 words, never over 1,200.
- On review pages, a bold heading with code in it renders properly instead of showing `**`.

**Why:** The first real `/ck:brief` ran over its cap, reported a valid file as invalid, and could not start a proper run when typed directly.

**Pull request:** [#17](https://github.com/code-katz/ck/pull/17)  
**Served:** from `main`, with no tag

[Back to the list](#releases)

## 0.1.2

**A direct /ck:brief reads earlier work** · 2026-10-03

**What you get**

- A `/ck:brief` you type directly reads the opportunity analysis and the market research when they exist.

**Served:** from `main`, with no tag

[Back to the list](#releases)

## 0.1.1

**The review loop asks before it changes** · 2026-10-03

**What you get**

- The review page's banner says not to send comments to Claude.
- When you say "done", the local session proposes one change per comment in the chat, applies only what you approve, republishes once, and leaves the comment threads to you.
- The opportunity analysis no longer carries hand-off briefs.

**Why:** In the first real review, a comment sent to Claude woke a cloud session instead of the local one, so two sessions worked on one file.

**Served:** from `main`, with no tag

[Back to the list](#releases)

## 0.1.0

**The first version** · 2026-09-09

**What you get**

- The idea, market and design commands.

No release record was kept for it.

[Back to the list](#releases)
