# Releases

Every version of ck, newest first. Pick a version to read what it added. For what ck does as a whole, see the [README](README.md#what-ck-does-today).

ck reaches projects from two places. **Stable** is the `code-katz` marketplace on GitHub: a project that installs ck the normal way gets the version it points to, and it moves only after a release is tried. **ck-next** is a test marketplace on Will's Mac (`~/development/ck-next`): d20mob, hireling and the ck folder use it, so they get each release first. Each points to one version at a time.

| Version | Date | What it added |
|---|---|---|
| [0.1.49](#0149) | 2026-12-01 | The plan tool reads lettered stage ids, such as `P32-S7b`, so a stage can be added between two others without renumbering |
| [0.1.48](#0148) | 2026-11-28 | `/ck:issue` files tasks, puts a Test case (rows or `none`) on every bug, leaves the check labels to `/ck:cards`, and with `templates` sets up a repository's issue forms and labels |
| [0.1.47](#0147) | 2026-11-25 | Sable, a miniature painting advisor, joins the roster, with `/ck:sable` and a `ck:sable` subagent |
| [0.1.46](#0146) | 2026-11-19 | `/ck:cards verify` takes a group (issue numbers, epics, a file) |
| [0.1.45](#0145) | 2026-11-19 | Robin's card loop, `/ck:cards` |
| [0.1.44](#0144) | 2026-11-16 | ck no longer reads or writes a separate release log |
| [0.1.43](#0143) | 2026-11-15 | An item plan of the release carries on after the release plan, `docs/build-plan.md` |
| [0.1.42](#0142) | 2026-11-15 | How we work 0.1.42 |
| [0.1.41](#0141) | 2026-11-14 | A worktree uses the main checkout's team file |
| [0.1.40](#0140) | 2026-11-14 | The plan's page stays current |
| [0.1.39](#0139) | 2026-11-14 | The ck-only fixes from the regression review |
| [0.1.38](#0138) | 2026-11-14 | Checks that cost |
| [0.1.37](#0137) | 2026-11-14 | `/ck:issue` files a tester's report into a GitHub issue list, drafted first and filed on your word |
| [0.1.36](#0136) | 2026-11-13 | The release check |
| [0.1.35](#0135) | 2026-11-13 | Iris welcomes AI art and credits the model in `assets/MANIFEST.md` |
| [0.1.34](#0134) | 2026-11-13 | Model names may be written down |
| [0.1.33](#0133) | 2026-11-13 | The install a session loads |
| [0.1.32](#0132) | 2026-11-09 | Fable 5.2 |
| [0.1.31](#0131) | 2026-11-09 | One link for every page |
| [0.1.30](#0130) | 2026-11-09 | The model back in the title, and phases that carry on |
| [0.1.29](#0129) | 2026-11-07 | Every page names its project |
| [0.1.28](#0128) | 2026-11-06 | Two endings |
| [0.1.27](#0127) | 2026-11-05 | The model and effort follow the job |
| [0.1.26](#0126) | 2026-11-05 | The drawing's link |
| [0.1.25](#0125) | 2026-11-04 | The stage's model |
| [0.1.24](#0124) | 2026-11-03 | Lane endings |
| [0.1.23](#0123) | 2026-11-03 | A pull request's own cost, on the right pull request, with one line in the session |
| [0.1.22](#0122) | Not released | Held for lanes, which did not ship |
| [0.1.21](#0121) | 2026-10-30 | Short listings and a lighter memory gate (lean review R1 and R3) |
| [0.1.20](#0120) | 2026-10-30 | A team per project |
| [0.1.19](#0119) | 2026-10-28 | `/ck:cost` |
| [0.1.18](#0118) | 2026-10-27 | A shorter `/ck:do` with no cost guess |
| [0.1.17](#0117) | 2026-10-27 | `/ck:start` puts up chips again |
| [0.1.16](#0116) | 2026-10-27 | A shorter `/ck:start` |
| [0.1.15](#0115) | 2026-10-26 | Current models |
| [0.1.14](#0114) | 2026-10-26 | Questions in the message, never in the app's box |
| [0.1.13](#0113) | 2026-10-26 | The memory gate |
| [0.1.12](#0112) | 2026-10-26 | `/ck:claude-md` |
| [0.1.11](#0111) | 2026-10-19 | The question rule at session start |
| [0.1.10](#0110) | 2026-10-12 | `/ck:do`, `/ck:plan`, `/ck:start` |
| [0.1.9](#019) | 2026-10-07 | `/ck:next` shows the whole pipeline as a table |
| [0.1.8](#018) | 2026-10-07 | Fixes to the resume check |
| [0.1.7](#017) | 2026-10-07 | A stopped run restarts at a named stage |
| [0.1.6](#016) | 2026-10-05 | Team, roadmap and market research become skills |
| [0.1.5](#015) | 2026-10-05 | The PRD panel is opt-in (`--panel`) |
| [0.1.4](#014) | 2026-10-05 | Length rules first |
| [0.1.3](#013) | 2026-10-04 | `/ck:brief` owns its run and its review |
| [0.1.2](#012) | 2026-10-03 | A direct `/ck:brief` reads the opportunity and market research |
| [0.1.1](#011) | 2026-10-03 | The review loop proposes a change before it makes one |
| [0.1.0](#010) | 2026-09-09 | The first version |

## 0.1.49

**Date:** 2026-12-01

The plan tool reads lettered stage ids, such as `P32-S7b`, so a stage can be added between two others without renumbering.

**Pull request:** [#122](https://github.com/code-katz/ck/pull/122)  
**Tag:** [v0.1.49](https://github.com/code-katz/ck/releases/tag/v0.1.49)  
**Served by:** ck-next

[Back to the list](#releases)

## 0.1.48

**Date:** 2026-11-28

`/ck:issue` files tasks, puts a Test case (rows or `none`) on every bug, leaves the check labels to `/ck:cards`, and with `templates` sets up a repository's issue forms and labels.

**Pull request:** [#119](https://github.com/code-katz/ck/pull/119)  
**Tag:** [v0.1.48](https://github.com/code-katz/ck/releases/tag/v0.1.48)  
**Served by:** stable

[Back to the list](#releases)

## 0.1.47

**Date:** 2026-11-25

Sable, a miniature painting advisor, joins the roster, with `/ck:sable` and a `ck:sable` subagent.

**Pull request:** [#117](https://github.com/code-katz/ck/pull/117)  
**Tag:** [v0.1.47](https://github.com/code-katz/ck/releases/tag/v0.1.47)  
**Served by:** stable and ck-next

[Back to the list](#releases)

## 0.1.46

**Date:** 2026-11-19

`/ck:cards verify` takes a group (issue numbers, epics, a file); a bug's row comes from its Test Case field first.

**Pull request:** [#115](https://github.com/code-katz/ck/pull/115)  
**Tag:** [v0.1.46](https://github.com/code-katz/ck/releases/tag/v0.1.46)  
**Served by:** stable and ck-next

[Back to the list](#releases)

## 0.1.45

**Date:** 2026-11-19

Robin's card loop, `/ck:cards`: re-run only the cards behind fixed bugs, and mark each one verified or re-open it.

**Pull request:** [#113](https://github.com/code-katz/ck/pull/113)  
**Tag:** [v0.1.45](https://github.com/code-katz/ck/releases/tag/v0.1.45)

[Back to the list](#releases)

## 0.1.44

**Date:** 2026-11-16

ck no longer reads or writes a separate release log: its rules, release steps and commands drop it.

**Pull request:** [#100](https://github.com/code-katz/ck/pull/100)  
**Tag:** [v0.1.44](https://github.com/code-katz/ck/releases/tag/v0.1.44)

[Back to the list](#releases)

## 0.1.43

**Date:** 2026-11-15

An item plan of the release carries on after the release plan, `docs/build-plan.md`.

**Pull request:** [#96](https://github.com/code-katz/ck/pull/96)  
**Tag:** [v0.1.43](https://github.com/code-katz/ck/releases/tag/v0.1.43)  
**Served by:** stable and ck-next

[Back to the list](#releases)

## 0.1.42

**Date:** 2026-11-15

How we work 0.1.42: a session that started others is not done while they run.

**Pull request:** [#92](https://github.com/code-katz/ck/pull/92)  
**Tag:** [v0.1.42](https://github.com/code-katz/ck/releases/tag/v0.1.42)

[Back to the list](#releases)

## 0.1.41

**Date:** 2026-11-14

A worktree uses the main checkout's team file.

**Pull request:** [#91](https://github.com/code-katz/ck/pull/91)  
**Tag:** [v0.1.41](https://github.com/code-katz/ck/releases/tag/v0.1.41)

[Back to the list](#releases)

## 0.1.40

**Date:** 2026-11-14

The plan's page stays current: `/ck:start` republishes it on every State change.

**Pull request:** [#90](https://github.com/code-katz/ck/pull/90)  
**Tag:** [v0.1.40](https://github.com/code-katz/ck/releases/tag/v0.1.40)

[Back to the list](#releases)

## 0.1.39

**Date:** 2026-11-14

The ck-only fixes from the regression review: endings for lanes and cards, Chrome for an unpublished review page, a guard on How we work's wording.

**Pull request:** [#89](https://github.com/code-katz/ck/pull/89)  
**Tag:** [v0.1.39](https://github.com/code-katz/ck/releases/tag/v0.1.39)

[Back to the list](#releases)

## 0.1.38

**Date:** 2026-11-14

Checks that cost: How we work 0.1.38's CI rule, and Alex's cost line.

**Pull request:** [#86](https://github.com/code-katz/ck/pull/86)  
**Tag:** [v0.1.38](https://github.com/code-katz/ck/releases/tag/v0.1.38)

[Back to the list](#releases)

## 0.1.37

**Date:** 2026-11-14

`/ck:issue` files a tester's report into a GitHub issue list, drafted first and filed on your word.

**Pull request:** [#85](https://github.com/code-katz/ck/pull/85)  
**Tag:** [v0.1.37](https://github.com/code-katz/ck/releases/tag/v0.1.37)

[Back to the list](#releases)

## 0.1.36

**Date:** 2026-11-13

The release check: `installs.py verify` and `RELEASING.md`.

**Pull request:** [#82](https://github.com/code-katz/ck/pull/82)  
**Tag:** [v0.1.36](https://github.com/code-katz/ck/releases/tag/v0.1.36)

[Back to the list](#releases)

## 0.1.35

**Date:** 2026-11-13

Iris welcomes AI art and credits the model in `assets/MANIFEST.md`.

**Pull request:** [#83](https://github.com/code-katz/ck/pull/83)  
**Tag:** [v0.1.35](https://github.com/code-katz/ck/releases/tag/v0.1.35)

[Back to the list](#releases)

## 0.1.34

**Date:** 2026-11-13

Model names may be written down: How we work 0.1.34 drops the rule against them.

**Pull request:** [#81](https://github.com/code-katz/ck/pull/81)  
**Tag:** [v0.1.34](https://github.com/code-katz/ck/releases/tag/v0.1.34)

[Back to the list](#releases)

## 0.1.33

**Date:** 2026-11-13

The install a session loads: `installs.py set` puts every install record on one version, a session-start check names a stale load, and chip names never fall back to the job word.

**Pull request:** [#80](https://github.com/code-katz/ck/pull/80)  
**Tag:** [v0.1.33](https://github.com/code-katz/ck/releases/tag/v0.1.33)

[Back to the list](#releases)

## 0.1.32

**Date:** 2026-11-09

Fable 5.2: the six judgment seats and Fable pins move from Fable 5.1 to the cheaper Fable 5.2.

**Pull request:** [#76](https://github.com/code-katz/ck/pull/76)  
**Tag:** [v0.1.32](https://github.com/code-katz/ck/releases/tag/v0.1.32)

[Back to the list](#releases)

## 0.1.31

**Date:** 2026-11-09

One link for every page: every page a session shows you is published and given as a `claude.ai` link, or opened in Chrome by the session when it cannot be; never a `file:///` link or an address to paste; How we work 0.1.31.

**Pull request:** [#74](https://github.com/code-katz/ck/pull/74)  
**Tag:** [v0.1.31](https://github.com/code-katz/ck/releases/tag/v0.1.31)

[Back to the list](#releases)

## 0.1.30

**Date:** 2026-11-09

The model back in the title, and phases that carry on: stage titles name the model and effort, stages open only through `/ck:start`, and a release's phases carry on from plan to plan (`plan.py next`); How we work 0.1.30.

**Pull request:** [#72](https://github.com/code-katz/ck/pull/72)  
**Tag:** [v0.1.30](https://github.com/code-katz/ck/releases/tag/v0.1.30)

[Back to the list](#releases)

## 0.1.29

**Date:** 2026-11-07

Every page names its project: review pages, galleries and `/ck:do` mockups carry the project's name in their title and banner line, from the git repository's main checkout; `--project` overrides it.

**Pull request:** [#68](https://github.com/code-katz/ck/pull/68)  
**Tag:** [v0.1.29](https://github.com/code-katz/ck/releases/tag/v0.1.29)

[Back to the list](#releases)

## 0.1.28

**Date:** 2026-11-06

Two endings: every message ends with what is left in the session or "This session can be closed.", never "nothing is needed"; How we work 0.1.28.

**Pull request:** [#64](https://github.com/code-katz/ck/pull/64)  
**Tag:** [v0.1.28](https://github.com/code-katz/ck/releases/tag/v0.1.28)

[Back to the list](#releases)

## 0.1.27

**Date:** 2026-11-05

The model and effort follow the job: five job words in Who, each a model and an effort in `tiers.conf`, pins for any other point, chips with both, cost by model and effort; How we work 0.1.27.

**Pull request:** [#62](https://github.com/code-katz/ck/pull/62)  
**Tag:** [v0.1.27](https://github.com/code-katz/ck/releases/tag/v0.1.27)

[Back to the list](#releases)

## 0.1.26

**Date:** 2026-11-05

The drawing's link: every message that shows or changes a drawing gives the page's link with the picture; How we work 0.1.26.

**Pull request:** [#59](https://github.com/code-katz/ck/pull/59)  
**Tag:** [v0.1.26](https://github.com/code-katz/ck/releases/tag/v0.1.26)

[Back to the list](#releases)

## 0.1.25

**Date:** 2026-11-04

The stage's model: a stage session on the wrong model stops and waits, whoever wrote its brief; How we work 0.1.25.

**Pull request:** [#57](https://github.com/code-katz/ck/pull/57)  
**Tag:** [v0.1.25](https://github.com/code-katz/ck/releases/tag/v0.1.25)

[Back to the list](#releases)

## 0.1.24

**Date:** 2026-11-03

Lane endings: no pipeline table or next command in a lane; How we work 0.1.24.

**Pull request:** [#55](https://github.com/code-katz/ck/pull/55)  
**Tag:** [v0.1.24](https://github.com/code-katz/ck/releases/tag/v0.1.24)

[Back to the list](#releases)

## 0.1.23

**Date:** 2026-11-03

A pull request's own cost, on the right pull request, with one line in the session.

**Pull request:** [#54](https://github.com/code-katz/ck/pull/54)  
**Tag:** [v0.1.23](https://github.com/code-katz/ck/releases/tag/v0.1.23)

[Back to the list](#releases)

## 0.1.22

**Date:** not released

Held for lanes, which did not ship.

[Back to the list](#releases)

## 0.1.21

**Date:** 2026-10-30

Short listings and a lighter memory gate (lean review R1 and R3).

**Pull request:** [#53](https://github.com/code-katz/ck/pull/53)  
**Tag:** [v0.1.21](https://github.com/code-katz/ck/releases/tag/v0.1.21)

[Back to the list](#releases)

## 0.1.20

**Date:** 2026-10-30

A team per project: `.claude/ck-team.conf`, `/ck:team show`, `invite` and `drop`, a session paragraph naming the team, and casting only from it.

**Pull request:** [#51](https://github.com/code-katz/ck/pull/51)  
**Tag:** [v0.1.20](https://github.com/code-katz/ck/releases/tag/v0.1.20)

[Back to the list](#releases)

## 0.1.19

**Date:** 2026-10-28

`/ck:cost`: a session's tokens and dollars by lane and kind, a cost line once there is a pull request, the table posted at merge.

**Pull request:** [#50](https://github.com/code-katz/ck/pull/50)  
**Tag:** [v0.1.19](https://github.com/code-katz/ck/releases/tag/v0.1.19)

[Back to the list](#releases)

## 0.1.18

**Date:** 2026-10-27

A shorter `/ck:do` with no cost guess; its git steps in `scripts/do.sh`.

**Pull request:** [#49](https://github.com/code-katz/ck/pull/49)  
**Tag:** [v0.1.18](https://github.com/code-katz/ck/releases/tag/v0.1.18)

[Back to the list](#releases)

## 0.1.17

**Date:** 2026-10-27

`/ck:start` puts up chips again.

**Pull request:** [#46](https://github.com/code-katz/ck/pull/46)  
**Tag:** [v0.1.17](https://github.com/code-katz/ck/releases/tag/v0.1.17)

[Back to the list](#releases)

## 0.1.16

**Date:** 2026-10-27

A shorter `/ck:start`; a bar in a code span stays in its table cell.

**Pull request:** [#45](https://github.com/code-katz/ck/pull/45)  
**Tag:** [v0.1.16](https://github.com/code-katz/ck/releases/tag/v0.1.16)

[Back to the list](#releases)

## 0.1.15

**Date:** 2026-10-26

Current models: Opus 5.5, Sonnet 5.5, Haiku 5.5.

**Pull request:** [#44](https://github.com/code-katz/ck/pull/44)  
**Tag:** [v0.1.15](https://github.com/code-katz/ck/releases/tag/v0.1.15)

[Back to the list](#releases)

## 0.1.14

**Date:** 2026-10-26

Questions in the message, never in the app's box.

**Pull request:** [#43](https://github.com/code-katz/ck/pull/43)  
**Tag:** [v0.1.14](https://github.com/code-katz/ck/releases/tag/v0.1.14)

[Back to the list](#releases)

## 0.1.13

**Date:** 2026-10-26

The memory gate.

**Pull request:** [#40](https://github.com/code-katz/ck/pull/40)  
**Tag:** [v0.1.13](https://github.com/code-katz/ck/releases/tag/v0.1.13)

[Back to the list](#releases)

## 0.1.12

**Date:** 2026-10-26

`/ck:claude-md`.

**Pull request:** [#39](https://github.com/code-katz/ck/pull/39)  
**Tag:** [v0.1.12](https://github.com/code-katz/ck/releases/tag/v0.1.12)

[Back to the list](#releases)

## 0.1.11

**Date:** 2026-10-19

The question rule at session start.

**Pull request:** [#38](https://github.com/code-katz/ck/pull/38)  
**Tag:** [v0.1.11](https://github.com/code-katz/ck/releases/tag/v0.1.11)  
**Note:** Reverted in 0.1.12, not coming back

[Back to the list](#releases)

## 0.1.10

**Date:** 2026-10-12

`/ck:do`, `/ck:plan`, `/ck:start`.

**Pull request:** [#25](https://github.com/code-katz/ck/pull/25)  
**Tag:** [v0.1.10](https://github.com/code-katz/ck/releases/tag/v0.1.10)

[Back to the list](#releases)

## 0.1.9

**Date:** 2026-10-07

`/ck:next` shows the whole pipeline as a table.

**Served:** from `main`, with no tag

[Back to the list](#releases)

## 0.1.8

**Date:** 2026-10-07

Fixes to the resume check.

**Pull requests:** [#21](https://github.com/code-katz/ck/pull/21), [#22](https://github.com/code-katz/ck/pull/22), [#23](https://github.com/code-katz/ck/pull/23)  
**Served:** from `main`, with no tag

[Back to the list](#releases)

## 0.1.7

**Date:** 2026-10-07

A stopped run restarts at a named stage; workflow tests with stub agents.

**Pull requests:** [#21](https://github.com/code-katz/ck/pull/21), [#22](https://github.com/code-katz/ck/pull/22), [#23](https://github.com/code-katz/ck/pull/23)  
**Served:** from `main`, with no tag

[Back to the list](#releases)

## 0.1.6

**Date:** 2026-10-05

Team, roadmap and market research become skills.

**Pull request:** [#20](https://github.com/code-katz/ck/pull/20)  
**Served:** from `main`, with no tag

[Back to the list](#releases)

## 0.1.5

**Date:** 2026-10-05

The PRD panel is opt-in (`--panel`).

**Pull request:** [#19](https://github.com/code-katz/ck/pull/19)  
**Served:** from `main`, with no tag

[Back to the list](#releases)

## 0.1.4

**Date:** 2026-10-05

Length rules first; validators count; the rewrite may not grow.

**Pull request:** [#18](https://github.com/code-katz/ck/pull/18)  
**Served:** from `main`, with no tag

[Back to the list](#releases)

## 0.1.3

**Date:** 2026-10-04

`/ck:brief` owns its run and its review.

**Pull request:** [#17](https://github.com/code-katz/ck/pull/17)  
**Served:** from `main`, with no tag

[Back to the list](#releases)

## 0.1.2

**Date:** 2026-10-03

A direct `/ck:brief` reads the opportunity and market research.

**Served:** from `main`, with no tag

[Back to the list](#releases)

## 0.1.1

**Date:** 2026-10-03

The review loop proposes a change before it makes one.

**Served:** from `main`, with no tag

[Back to the list](#releases)

## 0.1.0

The first version, from the first commits on 2026-09-09: the idea, market and design commands. No release record was kept for it.

[Back to the list](#releases)
