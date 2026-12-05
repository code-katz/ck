# The ck tutorial

This tutorial walks you through ck from first idea to a tested product. It is written for someone who uses Claude, has a product idea, and is not a developer. You do not need to read code to follow it.

It has three parts:

1. [How ck works with Claude](#part-1-how-ck-works-with-claude): what ck adds and the few ideas everything else rests on.
2. [From opportunity to plan](#part-2-from-opportunity-to-plan): the steps that turn an idea into an approved build plan.
3. [Development cycles](#part-3-development-cycles): how the plan is built, tested and released, one piece at a time.

**The example.** One made-up product runs through the whole tutorial: a booking app for a mobile bike repair van. Riders book a repair at home, see when the van will arrive, and pay when the job is done; the mechanic gets a route for the day. It needs screens to design, an app for riders, the system behind it that keeps the bookings and payments, and a launch to market. It starts as "the bike repair app" and gets its name, **Kickstand**, in Part 2. Wherever you see it, put your own idea in its place.

If you have not installed ck yet, follow [How to start](../README.md#how-to-start) in the README first.

---

## Part 1: How ck works with Claude

### What ck adds to Claude Code

Claude Code is Claude working inside a folder on your computer: it can read and write files there and run commands. ck is a plugin, an add-on you install into Claude Code. It adds three things:

1. **A team.** Named specialists, called personas, each with one job: River the product manager, Toni for marketing, Akira the lead developer, Kai the designer, Robin the tester, Morgan the security lead, Quinn the project manager, and more.
2. **Commands.** Short instructions you type that start one piece of work, each in the same way every time. Every ck command starts with `/ck:`, such as `/ck:brief` or `/ck:plan`.
3. **Ways of working.** Rules that keep you in charge: you review every document on a page, nothing joins your product until you say so, and nothing is remembered between sessions without your OK.

### Personas: switching and handing over

You can work with a persona in two ways.

- **Switch to one.** Type `/ck:river` and the session you are in becomes River for the rest of the session. River then speaks to you directly, on the Claude model your session already uses.
- **Hand one a task.** Claude can pass a single task to `ck:river` (no slash), which runs in the background as a helper that does one job and reports back. A helper runs on the Claude model set for that persona, so River's big decisions go to the strongest model, and everyday building goes to a less expensive one.

You rarely need to do either by hand. The commands below bring in the right personas for each step.

### Commands run only when you type them

ck's commands start only when you type them. Claude will not start `/ck:prd` on its own because you mentioned requirements, and a command you paste in reaches Claude as plain text, not as the command. So:

**Type each command; don't paste it.**

When you are not sure what comes next, type `/ck:next`. It shows the whole path as a table, marks where your project stands on it, and tells you the one thing to run next.

### Review pages you comment on

Every document ck writes for a decision comes to you as a private page, with one link. You review it the way you would a shared document:

1. Open the link signed in to your Claude account.
2. Switch the page to comment mode from the bar at the top.
3. Click the passage you want to comment on and type. Do not send the comment to Claude; your session reads it.
4. Say "done" in your Claude Code session when you have finished.

Claude then proposes one change per comment, numbered. You answer each by number with yes, no, or a correction. Only the changes you approve are made, and the same link shows the new version. Commenting on your own pages needs a Max plan.

### The memory gate

Claude Code can save notes to a memory that later sessions read. A wrong or outdated memory can quietly steer every session after it, so ck puts a gate in front of it. Before any session saves a memory, it shows you the text, says whether it belongs in memory or in the project's `CLAUDE.md` (the project's written rules) and why, and lists anything already saved that says the same or the opposite. You pick:

1. **Save to memory**
2. **Add to CLAUDE.md** (the change waits for your OK before it joins the project; Part 3 explains how)
3. **Don't save**

Nothing is saved until you choose. The gate is not a command; it runs on its own.

**How Claude uses each one.**

- **Memory** is a folder of short notes on your own computer, one note per fact, with an index file, `MEMORY.md`, that lists them in a line each. Every new session reads the index, and opens a note only when its subject comes up. Memory belongs to you, on this computer only: it is not part of the project, and nobody else working on the project sees it.
- **`CLAUDE.md`** is a file in the project itself. Every session reads all of it before it does anything, so it works as the project's standing rules. Because it is part of the project, a change to it waits for your OK like any other change, and everyone working on the project gets it.

**Which to pick.**

- Pick **Save to memory** for a fact a session only needs now and then: where a program is installed on this computer, a mistake an earlier session made that the next one should avoid, or a preference that is only yours.
- Pick **Add to CLAUDE.md** for a rule every session must know from the start: how work is reviewed, what needs your word, how things are named. If you would be annoyed to find a session did not know it, it belongs here.
- Pick **Don't save** when it is already written down somewhere (the gate names where), or when it only mattered for today's work.

If the new note says the opposite of something already saved, the gate shows you both, and you decide which one stands.

### Sessions and chips

A session is one conversation with Claude Code, shown as a row in the app's sidebar. During the build, each piece of work runs in a session of its own, so one job never gets tangled with another.

ck never opens a session by itself. When a command has work for a new session, it puts up a **chip**: a card in the conversation with the session's title on it. The session starts only when you click the chip. A typical line from ck is:

> Chip up: `[R1-P2-S1] [Akira Opus medium] Build the day's route`. Click it to start it.

### Each stage on its own model and effort

Each job runs on the Claude model and the effort it needs. The effort is how hard the model thinks before it answers: higher effort is slower and costs more. Designing something new gets the strongest setting; a small edit gets a cheaper one. The session's title shows both at a glance: in `[R1-P2-S1] [Akira Opus medium] Build the day's route`, Akira does the job, on Claude Opus, at medium effort.

Every session checks its own model and effort before it does any work. If they are not the ones its stage is planned for, it stops and says:

> This session is on <your model> at <your effort> effort, and the plan puts this stage on <model> at <effort>. Pick them in the model menu, then say go.

Pick them in the app's model menu and say "go".

### You decide; ck proposes

This is the rule behind everything else. Every name, number, priority and choice in your product is yours. ck's team writes drafts, suggests options and recommends one, but it waits for your word before anything becomes part of your product: a document is changed only after you approve the change, a plan is used only after you approve it, and work is merged only when you say "merge".

---

## Part 2: From opportunity to plan

This part takes the bike repair app from a sentence to an approved build plan, and gives it a name on the way. Each step writes one document into your project folder, in the same shape every time, and most end with a review page.

Type `/ck:next` at any point to see this path as a table:

| # | Step | What it writes | Can you skip it? |
|---|---|---|---|
| 1 | `/ck:opportunity <idea>` | `docs/opportunity.md` | Yes, if you start from `/ck:brief <idea>` |
| 2 | `/ck:market-research` | `docs/market-research.md` | Yes, it is optional |
| 3 | `/ck:brief` | `docs/brief.md` | No |
| any | `/ck:panel <question>` | `docs/decisions/` | Any time you face a hard choice; here it names the product |
| 4 | `/ck:team` | `docs/TEAM.md` | It is the usual next step; the PRD can run without it |
| 5 | `/ck:prd` | `docs/PRD.md` | No |
| 6 | `/ck:roadmap` | `ROADMAP.md` | No |
| 7 | `/ck:architecture` | `docs/ARCHITECTURE.md` | Not needed for the plan, but the plan and the designs read it |
| 8 | `/ck:brand-guide` | `docs/brand-guide.md` and `brand/` | Yes, if you do not need a brand yet |
| 9 | `/ck:design <feature>` | `docs/design/<feature>/` | Once per feature, when a feature needs screens |
| 10 | `/ck:plan` | `docs/build-plan.md` | No |

Every step that needs an earlier document checks for it first. If it is missing, the step says which command writes it and stops, so you cannot run them in the wrong order by mistake.

Most steps run in the background for a few minutes. You can keep working; Claude tells you when the document is ready. If a step stops partway, everything so far is kept, and typing the same command again carries on from where it stopped.

### 1. Opportunity: is this worth building?

**The goal:** Decide whether the idea is worth building before you spend anything on it.

```
/ck:opportunity A booking app for a mobile bike repair van: riders book a repair at home, see when the van will arrive, and pay when it is done; the mechanic gets a route for the day.
```

River sets out the idea. Then Toni (the market), Akira (how hard it is to build) and a specialist in the product's field each write a section with a source behind every claim, and River puts them together. You get `docs/opportunity.md`: what the product is, who it is for, what the market looks like, and whether it is worth doing.

The review page asks one question at the top: "Imagine this was built and nobody wanted it. What did we get wrong?" Your answer is added to the list of risks.

**Skip it when** you already know the idea is worth doing. Go straight to `/ck:brief` with the idea in a sentence.

### 2. Market research: go deeper (optional)

**The goal:** Learn how the market really works, with a source behind every finding, before you commit to a direction.

```
/ck:market-research how mobile bike mechanics take bookings today
```

Toni plans the questions, several researchers answer them from the web at the same time, a final check marks anything without a source or that contradicts itself, and Toni writes `docs/market-research.md`. The words after the command are an optional focus. The review asks: "Which finding here would change what you build, and which do you not believe?"

**Skip it when** the opportunity analysis already tells you enough. `/ck:next` marks it as skipped once a later step is done.

### 3. Brief: the problem, the user, the number

**The goal:** Agree on the one problem, the one main user and the one number the app must move, and the smallest version that moves it.

```
/ck:brief
```

With an opportunity analysis in place, you type nothing after the command; the brief starts from it. Toni first looks at similar products already on the market, then River writes `docs/brief.md`: the problem, the one main user, the number that should move if the app works, and a smaller first version.

The review asks: "Is the smaller first version under Scope the one to build, or does the idea need its full shape?" For the bike repair app, the smaller version might be booking a repair only, with no live arrival times and no paying in the app.

### Naming it: a panel

**The goal:** Give the product a name you are happy to build a brand on.

```
/ck:panel What should we call a booking app for a mobile bike repair van?
```

ck has no step whose only job is naming, and the brand guide uses the name it is given. The panel is the right tool for a choice like this: River, Toni and Kai argue the question, each on a different Claude model, and a memo in `docs/decisions/` shows the names they put forward and where they disagree. For the bike repair app, the memo might weigh Spokesmith, Pedal Call, Wrench Wagon and Kickstand. You pick; here, **Kickstand**: a friendly bike word that hints at "park it and we'll come to you".

ck does not check whether a name is already in use. Do that yourself before you build a brand on it.

The panel works for any hard question, at any step. Later, for example: `/ck:panel Should Kickstand charge a call-out fee?`

### 4. Team: who works on this product

**The goal:** Put the right specialists on the product, and give every document one owner.

```
/ck:team
```

River picks specialists from ck's full list, each one accepts or turns down the job, and River writes `docs/TEAM.md`: who is on Kickstand, who owns which document, and which kind of specialist is still missing. The review asks: "Is anyone on this cast who should not be, and is any seat missing that the product cannot do without?"

Every project starts with a core team (River, Quinn, Akira, Sasha, Kai, Robin, Alex and Morgan), kept in a small settings file, `.claude/ck-team.conf`, and ck suggests and uses only these. To see or change it without the full document:

- `/ck:team show` lists the team.
- `/ck:team invite <persona> [why]` adds one, such as `/ck:team invite toni marketing copy`.
- `/ck:team drop <persona> [why]` removes one.

### 5. PRD: the full requirements

**The goal:** Write down everything the product must do, clearly enough that each part can be built and checked.

```
/ck:prd
```

PRD stands for product requirements document: everything Kickstand must do, written so each part can be built and checked. River drafts `docs/PRD.md` from the brief, an automatic check makes sure nothing required is missing, and River adds a premortem: a short exercise that imagines the product has failed and asks why, before anything is built. The review asks: "Imagine this shipped on time and did not move the number. What went wrong?"

Add `--panel` (`/ck:prd --panel`) to have three specialists on three different Claude models challenge the draft before River rewrites it. It adds about half the cost of the run.

### 6. Roadmap: what to build first

**The goal:** Decide what gets built first, and what waits.

```
/ck:roadmap
```

River sorts the PRD's requirements into three groups, from must-have to later, each with a sign that it worked, and Quinn puts them in the order to build and writes `ROADMAP.md`. Running it again later updates the roadmap and adds a dated entry saying what changed.

### 7. Architecture: how it will be built

**The goal:** Choose how the product will be built, knowing what was turned down and why.

```
/ck:architecture
```

Akira recommends how to build Kickstand, from the PRD and the roadmap, with the other options it turned down and a premortem, in `docs/ARCHITECTURE.md`. With `--panel`, Morgan, Alex and Jordan challenge the draft first on three models.

You do not have to understand every technical choice. Comment where something is unclear, and ask what a choice means for cost, speed or what you can change later.

### 8. Brand guide: how it looks

**The goal:** Give the product one look that every screen follows.

```
/ck:brand-guide
```

Three rounds:

1. Toni writes how Kickstand should stand out from others like it, Iris designs four to six possible looks for the brand, and Kai shows a Kickstand screen in each. You pick two or three on a gallery page: "Which two or three directions should go forward, and what should change in them?"
2. Your picks are worked up in full in a second gallery: "Which one is the brand, and what are the final changes?"
3. Iris and Kai write `docs/brand-guide.md`, a record of the chosen direction in `docs/decisions/`, and the finished logo, colors and other files under `brand/final/`.

**Skip it when** a plain look is fine for now. The designs use the brand when there is one.

### 9. Design: three versions of each screen

**The goal:** See and choose each screen before any of it is built.

```
/ck:design booking screen
```

Type the feature's name, or its requirement number in the PRD, after the command. River pulls that feature's requirements, and Kai draws three labeled versions of its screens, each showing how it looks with nothing in it yet, while it loads, and when something goes wrong. You pick on a gallery page (a variant is one of the versions): "Which variant, and what should change in it?" Kai then finishes the one you chose in full and writes `docs/design/<feature>/spec.md`, the written details a builder follows, and Robin adds the checks that prove it works.

Run it once per feature that needs screens, before or during the build.

### 10. Plan: the approved staged plan

**The goal:** Turn the roadmap into jobs a session can each pick up alone, in a plan you approve.

```
/ck:plan
```

Quinn lays out the whole first version as a staged plan, `docs/build-plan.md`. It is a table in phases (big blocks of work), then stages (single jobs): each stage is one job with one owner, and each row says where that job stands. Under the table, each stage has a note with enough detail for a new session to do the job alone.

A Kickstand row might read:

| Stage | What | Who | State |
|---|---|---|---|
| R1-P2-S1 | Build the day's route | Akira, build | not started; could start now |

The job word (design, build, edit, review or write) sets the model and the effort that stage runs at.

After the review, ck asks: "Approve the plan as it stands? `/ck:start` opens sessions from an approved plan." Say "yes" and it answers "The plan is approved." It then offers to save the plan to the project, because a build session works from the saved copy.

For one piece of work later, such as a new feature after launch, type the work after the command: `/ck:plan Add reminder texts`. That plan goes under `docs/plan/`.


---

## Part 3: Development cycles

With an approved plan, Kickstand is built one stage at a time. This part follows one stage from start to finish, then covers the quick path for small tasks, testing, cost, and how ck itself reaches you.

A few words first:

- **Branch:** a separate copy of the product's files where one change is made, so it cannot disturb anything else until it is ready.
- **Pull request:** the request to bring a branch's change into the main product. A **draft** pull request is one that is not ready to merge yet.
- **Merge:** bringing the change in. In ck, this happens only when you say so.

### The board: `/ck:start`

```
/ck:start
```

With nothing after it, `/ck:start` brings the plan's State column (where each job stands) up to date from the sessions and their pull requests, refreshes the plan's page and gives you its link. Then it puts up a chip for each stage that could start now, three at a time. If more are ready, typing `/ck:start` again offers the next ones.

To open one stage by name, type it after the command: `/ck:start R1-P2-S1`. If that stage waits on another that is not done, ck asks before opening it.

Keep one session as the board session for the plan, the place you type `/ck:start`. It only keeps track; it does none of a stage's work itself.

### A stage session

Click a chip and a new session starts with the stage's title, such as `[R1-P2-S1] [Akira Opus medium] Build the day's route`. It:

1. Checks its own model and effort, and stops to tell you if they are not its stage's.
2. Works on its own branch, in its own copy of the project.
3. For a build stage, opens a draft pull request with the change.
4. Shows you what it made, with a link. Under the working rules `/ck:claude-md` writes (see "log it" below), a screen is drawn and approved by you before it is built.

Back on the board, say `running R1-P2-S1` once you have started it, if the board has not picked it up.

### "merge N"

Nothing joins your product until you say so. When a stage's work is ready, say `merge` and the pull request's number, such as `merge 42`, in a message of its own. Saying `merge R1-P2-S1` in the board session works too: it merges the work, marks the row done, and says what could start now.

If one of the automatic tests that run on GitHub is failing or still running, ck says which and asks "Merge anyway?"

When a stage that is done later turns out to have a fault, `/ck:start fix R1-P2-S1 <what is wrong>` puts up a chip for a session that fixes that one fault. The stage stays done.

### "log it" and the records

ck can write your project's working rules into its `CLAUDE.md`, with `/ck:claude-md`. Those rules keep two records: the roadmap's list of what works and what is missing, and the list of versions released. They are not updated each time a stage merges. When you want them brought up to date, say "log it": a session writes the records on a branch of its own and opens a draft pull request whose title starts `Log it:`, which merges on "merge N" like any other.

### The quick path: `/ck:do`

Not every change needs a plan. For one small task:

```
/ck:do Change the booking button to say "Book a repair"
```

ck replies with a plan of a few lines, such as:

```
1. Sasha builds it on its own branch. You say merge.
Go?
```

Say "go". The personas work in the background, each on its own Claude model. Add "mockup first" to the task to see a drawing before anything is built; you answer "ok" to it. When the build is back, ck says what changed and whether the tests pass, and asks: merge, open a pull request, or discard. There are no documents and no review pages on this path.

If the task is too big for the quick path (more than three steps, a choice between options, or one of the documents from Part 2), `/ck:do` says so and names the right command.

### Tester reports: `/ck:issue`

GitHub is the website where your project's files are kept. It also keeps a list of reported problems and requests, each one called an issue. When someone testing Kickstand sends you a report, paste it after the command: an email, a message, a note from Apple's TestFlight testing app, or a screenshot.

```
/ck:issue The arrival time stays on "finding your mechanic" after I book.
```

ck decides whether it is a bug, a feature or a task (it asks "Bug, feature or task?" if it cannot tell), fills in your project's report form on GitHub, and searches for an issue that already covers it. The draft is shown to you first, with no tester's name, email or phone number in it. Say `file` to send it to GitHub, or say what to change. If an open issue already covers it, the draft is a comment on that issue instead.

Every bug carries a **Test case:** line: the rows of the journey card that caught it, or `none`.

To set up a project on GitHub for this, type `/ck:issue templates`. It writes the bug, feature and task forms the project lacks, adds a Test case box to the bug form, makes the `to verify` and `verified` labels (tags shown on an issue), and lists the settings to add in GitHub. All of it is shown first, and written only when you say `write`.

### Testing, and checking the fixes: `/ck:cards`

A journey card is a written walk through one thing a person does with Kickstand, such as booking a repair, step by step, with what should happen at each row. Cards live in `docs/journeys/`, with a guide in `docs/journeys/README.md`.

```
/ck:cards
```

With nothing after it, ck puts up a chip for a Robin session that runs every card. Type card numbers, such as `/ck:cards 01 03`, to run only those. ck tells you the cost first (about $4 a card). Robin walks each card; every fault becomes a draft issue, and the run's drafts come to you on one review page and are filed on your one word `file`.

Then the loop:

1. A bug is fixed and its pull request is merged. The bug is labeled `to verify`.
2. You type `/ck:cards verify`. ck lists the bugs waiting to be checked and puts up a chip for a Robin session that re-runs exactly the cards behind them (about $3 a card). To check a group only, add issue numbers, a parent issue that groups others, or a file of issue numbers: `/ck:cards verify 41 44`.
3. Robin labels each bug `verified` when its rows pass, or re-opens it with what Robin saw.

Each run ends by rebuilding the project's bug list page from GitHub.

### What it cost: `/ck:cost`

```
/ck:cost
```

Shows what this session has cost so far, in dollars and in tokens (the units Claude's use is counted in): a row for the main session, each persona, and Claude Code's own behind-the-scenes work, and a column for each kind of token. Once a session has a pull request, a line after each answer shows the cost so far, and at merge the pull request gets a comment with its cost. `/ck:cost history` lists each pull request's cost.

### How a release of ck reaches you

ck itself ships new versions often, and every one is in the [release notes](../RELEASES.md). A new version reaches projects from two marketplaces (the places a plugin is installed from):

- **The regular marketplace** is `code-katz` on GitHub. If you installed ck the normal way, this is where yours comes from. It moves to a new version only after that version has been tried.
- **The test marketplace**, ck-next, is on the maker's own computer. A few projects use it, so they get each release first, and each release is run there on a real project before it is called done.

Each points to one version at a time.

---

That is the whole cycle: an idea, checked documents, an approved plan, stages built in their own sessions, merged on your word, tested by Robin, and verified when fixed. Type `/ck:next` whenever you are unsure what comes next.
