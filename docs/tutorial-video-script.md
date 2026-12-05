# ck video walkthrough: script

A script for recording a walkthrough of ck, in three chapters that follow the [written tutorial](tutorial.md). It is for a Claude user with a product idea who is not a developer.

- **Length:** 18 minutes. Chapter 1 runs 5:05, chapter 2 runs 6:45, chapter 3 runs 6:10.
- **Example product:** a booking app for a mobile bike repair van, used in every scene. It is "the bike repair app" until the panel names it **Kickstand** in scene 12.
- **Pace:** the narration is written at about 140 words a minute. Each scene's time allows for the narration and a short pause on screen.
- **Recording:** each command is typed on screen, never pasted. Long runs (a document being written, a session working) are cut to their result; the narration says they take a few minutes.

Each scene gives what is on screen, the narration, and its running time. The clock is the time at the end of the scene.

---

## Chapter 1: How ck works with Claude (5:05)

### Scene 1. Opening (0:30, clock 0:30)

**On screen:** The README's banner, then Claude Code open on an empty project folder named `bike-repair-app`.

**Narration:** You have a product idea, and you use Claude. ck turns Claude Code into a product team that takes your idea from a sentence to a tested product, while you make every decision. In this video we build a booking app for a mobile bike repair van, from the first idea to its first tested version. Along the way, we even give it a name.

### Scene 2. What ck adds (0:45, clock 1:15)

**On screen:** The README's "Direct your technical team" list, then the command list as `/ck:` is typed and Claude Code shows its suggestions.

**Narration:** ck is a plugin you install into Claude Code. It adds three things. A team: named specialists such as River the product manager, Akira the lead developer, Kai the designer and Robin the tester. Commands: each one starts a piece of work the same way every time, and they all begin with slash ck. And ways of working that keep you in charge: you review everything, and nothing joins your product until you say so.

### Scene 3. Personas (0:40, clock 1:55)

**On screen:** `/ck:river` is typed; River greets and asks what problem to frame. Then a background task row labeled `ck:river`.

**Narration:** You can work with a persona two ways. Type slash ck colon river and this session becomes River. Or Claude hands one task to River in the background, as a helper that reports back. A helper runs on its own Claude model, so big decisions get the strongest model, and everyday building gets a less expensive one. Most of the time the commands bring in the right people for you.

### Scene 4. Commands run only when typed (0:40, clock 2:35)

**On screen:** `/ck:next` is typed. The table of steps appears with every step `not started`, and the line under it: "Start with `/ck:opportunity` and describe your idea in a sentence."

**Narration:** ck's commands run only when you type them. Claude will not start one because you mentioned it, and a pasted command arrives as plain text. So type each command; don't paste it. When you are not sure what comes next, type slash ck colon next. It shows the whole path, where your project stands, and the one thing to do next.

### Scene 5. Review pages (0:50, clock 3:25)

**On screen:** A review page for the bike repair app's brief opens from its link. The banner's four steps are highlighted. Comment mode is switched on, a sentence is clicked and a comment typed. Back in Claude Code, "done" is typed; Claude lists numbered proposals; "1 yes, 2 no" is typed; the same link shows the new version.

**Narration:** Every document comes to you as a private page with one link. Open it, switch to comment mode, click a passage and type your comment, the way you would in a shared document. Don't send the comment to Claude; your session reads it. When you have finished, say done. Claude proposes one change per comment, numbered, and you answer each by number: yes, no, or a correction. Only what you approve changes, and the same link shows the new version. Commenting on your own pages needs a Max plan.

### Scene 6. The memory gate (0:35, clock 4:00)

**On screen:** A session about to save a memory. The proposal appears: the text, where it belongs, any overlap, and the three choices. "3" is typed; Claude answers "Not saved."

**Narration:** Claude Code can save notes that later sessions read. A wrong one quietly steers every session after it, so ck puts a gate in front. Before anything is saved, you see the text, where it belongs and why, and anything it repeats or contradicts. Then you choose: save to memory, add to the project's rules, or don't save.

### Scene 7. Sessions, chips, and the model for each job (0:45, clock 4:45)

**On screen:** A chip in the conversation: `[R1-P2-S1] [Akira Opus medium] Build the day's route`. The title is zoomed: the stage, the persona, the model, the effort. The chip is clicked and a new session appears in the sidebar. A second session opens on the wrong model and stops with "Pick them in the model menu, then say go."

**Narration:** During the build, each job runs in a session of its own. ck never opens one by itself: it puts up a chip, and the session starts only when you click it. The title tells you everything: the stage, who does it, the Claude model, and the effort, which is how hard the model thinks. Every session checks its own model and effort first. If they are wrong, it stops and tells you which to pick.

### Scene 8. You decide; ck proposes (0:20, clock 5:05)

**On screen:** Title card: "You decide. ck proposes."

**Narration:** One rule sits behind all of it. Every name, number and priority is yours. ck drafts, suggests and recommends, and then waits for your word.

---

## Chapter 2: From opportunity to plan (6:45)

### Scene 9. Opportunity (0:50, clock 5:55)

**On screen:** Typed: `/ck:opportunity A booking app for a mobile bike repair van: riders book a repair at home, see when the van will arrive, and pay when it is done; the mechanic gets a route for the day.` The reply: "Writing the opportunity analysis. River is framing it and up to four specialists are writing their sections; this takes a few minutes and runs in the background. I'll tell you when it's ready." Cut to the finished review page with its question at the top.

**Narration:** Chapter two: from idea to plan. Start with slash ck colon opportunity and the idea in a sentence. River sets out the idea, and specialists each write a section on the market, on how hard it is to build, and on the bike repair trade, with a source for every claim. The review page asks: imagine this was built and nobody wanted it; what did we get wrong? If you already know your idea is worth doing, you can skip this and start at the brief.

### Scene 10. Market research, optional (0:25, clock 6:20)

**On screen:** Typed: `/ck:market-research how mobile bike mechanics take bookings today`. Cut to `docs/market-research.md` with its sources.

**Narration:** Market research is optional. Toni plans the questions, researchers answer them from the web, and a final check flags anything without a source. Skip it when the opportunity already says enough.

### Scene 11. Brief (0:35, clock 6:55)

**On screen:** Typed: `/ck:brief`. Cut to the brief's review page, with its question: "Is the smaller first version under Scope the one to build, or does the idea need its full shape?" The Scope section shows "Booking a repair only: no live arrival times, no paying in the app".

**Narration:** The brief needs nothing after the command; it starts from the opportunity. It names the problem, the one main user, the number that should move, and a smaller first version. Here, that is booking a repair only, with no live arrival times and no paying in the app yet. The review asks whether that smaller version is the one to build.

### Scene 12. Naming it with the panel (0:40, clock 7:35)

**On screen:** Typed: `/ck:panel What should we call a booking app for a mobile bike repair van?` Cut to the memo in `docs/decisions/`: Spokesmith, Pedal Call, Wrench Wagon and Kickstand, with where River, Toni and Kai disagree. Typed: "Kickstand." Then a title card: **Kickstand**.

**Narration:** Our app needs a name. ck has no naming step, but a hard choice like this is what the panel is for. River, Toni and Kai each argue it on a different Claude model, and a memo shows the names and where they disagree. You pick: Kickstand, a friendly bike word. ck does not check whether a name is taken, so check that yourself.

### Scene 13. Team (0:30, clock 8:05)

**On screen:** Typed: `/ck:team`. Cut to the team list in `docs/TEAM.md`. Then `/ck:team show` and its list.

**Narration:** Slash ck colon team chooses who works on Kickstand and who owns what, and names any kind of specialist the product still needs. Team show lists the team, and team invite or team drop changes it.

### Scene 14. PRD (0:35, clock 8:40)

**On screen:** Typed: `/ck:prd`. Cut to the PRD's review page with its "what went wrong?" question at the top.

**Narration:** The PRD, the product requirements document, spells out everything Kickstand must do: booking, arrival times, payments, and the mechanic's route. River drafts it from the brief and asks you to imagine it has already failed: imagine this shipped on time and did not move the number; what went wrong? Add dash dash panel to have three specialists challenge it first.

### Scene 15. Roadmap (0:25, clock 9:05)

**On screen:** Typed: `/ck:roadmap`. Cut to `ROADMAP.md` with its three groups.

**Narration:** The roadmap sorts the requirements into three groups, from must-have to later, and puts them in the order to build. Run it again later and it adds a dated note of what changed.

### Scene 16. Architecture (0:30, clock 9:35)

**On screen:** Typed: `/ck:architecture`. Cut to the review page, scrolled to the options it turned down.

**Narration:** Akira recommends how to build Kickstand: the rider's app, the system that keeps bookings and payments, and how the route is worked out, with the other options it turned down and the ways it could fail. Comment where something is unclear, and ask what it means for cost or speed.

### Scene 17. Brand guide (0:40, clock 10:15)

**On screen:** Typed: `/ck:brand-guide`. The first gallery with five possible looks, each on a Kickstand screen. A comment picks two. Cut to the second gallery, then to `brand/final/`.

**Narration:** The brand guide takes three rounds. First, a gallery of possible looks for Kickstand, each shown on a real screen; you pick two or three. Then those are worked up in full and you pick one. Last, the brand guide and the finished logo, colors and files are written.

### Scene 18. Design (0:45, clock 11:00)

**On screen:** Typed: `/ck:design booking screen`. The gallery with versions A, B and C, each shown empty, loading and with an error. A comment: "B, with a bigger time picker." Cut to the finished screen and `docs/design/booking-screen/spec.md`.

**Narration:** For each feature with screens, slash ck colon design draws three versions, each showing how it looks when empty, while loading, and when something goes wrong. You pick one and say what to change. Kai finishes it in full with the written details a builder follows, and Robin adds the checks that prove it works.

### Scene 19. The plan (0:50, clock 11:50)

**On screen:** Typed: `/ck:plan`. The plan's review page: the table with Stage, What, Who and State, and the row `R1-P2-S1 | Build the day's route | Akira, build | not started; could start now`. Then: "Approve the plan as it stands? `/ck:start` opens sessions from an approved plan." Typed: `yes`. Reply: "The plan is approved."

**Narration:** Last, slash ck colon plan. Quinn lays out the first version in phases and stages: one job and one owner per row, and where each job stands. The job word sets the model and effort that stage runs at. Review it like any page, then approve it. Slash ck colon start opens sessions from the approved plan.

---

## Chapter 3: Development cycles (6:10)

### Scene 20. The board (0:45, clock 12:35)

**On screen:** Typed: `/ck:start`. The plan page's link, then three chips, the first `[R1-P2-S1] [Akira Opus medium] Build the day's route`, and the line "Chip up: ... Click it to start it."

**Narration:** Chapter three: building it. Slash ck colon start is your board. It brings every job's progress up to date, refreshes the plan's page, and puts up a chip for each stage that could start now, three at a time. Keep this as your board session. It does none of the work itself.

### Scene 21. A stage session (0:45, clock 13:20)

**On screen:** The chip is clicked. The new session checks its model and effort, works, and opens a draft pull request. The sidebar shows it beside the board session.

**Narration:** Click a chip and the stage gets a session of its own. It works on its own branch, a separate copy of the files, so nothing else is disturbed. When it is done, it opens a draft pull request: a request to bring the change into Kickstand, not yet ready to merge. It shows you what it made, with a link.

### Scene 22. Merge on your word, and fixes (0:35, clock 13:55)

**On screen:** In the board session, typed: `merge R1-P2-S1`. The board marks the row done and names what could start now. Then typed: `/ck:start fix R1-P2-S1 the route skips the last stop of the day`, and a fix chip appears.

**Narration:** Nothing merges until you say so. Say merge and the stage, or the pull request's number, in a message of its own. ck merges it, marks the row done, and tells you what can start now. If a finished stage turns out to have a fault, start fix puts up a chip for a session that fixes that one fault.

### Scene 23. "log it" (0:25, clock 14:20)

**On screen:** Typed: `log it`. A draft pull request titled `Log it: the day's route (R1-P2-S1, #12)`.

**Narration:** Your project's records, what works and what is missing, and the list of versions, are brought up to date when you say log it. They go on their own branch and merge on your word, like everything else.

### Scene 24. The quick path (0:45, clock 15:05)

**On screen:** Typed: `/ck:do Change the booking button to say "Book a repair"`. The reply: "1. Sasha builds it on its own branch. You say merge." and "Go?". Typed: `go`. Later: "Built on branch ... tests pass ... Merge ..., open a pull request, or discard?" Typed: `merge`.

**Narration:** Not every change needs a plan. Slash ck colon do takes one small task, shows a plan of a line or two, and waits for go. The work runs in the background and comes back on its own branch, with the test result. You say merge, pull request, or discard. Add mockup first to see a drawing before it is built.

### Scene 25. Tester reports (0:45, clock 15:50)

**On screen:** Typed: `/ck:issue The arrival time stays on "finding your mechanic" after I book.` The draft bug, with its form, labels and `**Test case:** none`, and "Say `file`, or say what to change." Typed: `file`. The reply: `#14` and its link. Then `/ck:issue templates`, briefly.

**Narration:** When a tester sends you a report, paste it after slash ck colon issue. ck sorts it as a bug, a feature or a task, fills in your report form, checks your project's list of reported problems on GitHub for one that already covers it, and strips out the tester's name and email. Nothing goes to GitHub until you say file. Issue templates sets up the report forms and tags the first time.

### Scene 26. Testing, and checking the fixes (0:55, clock 16:45)

**On screen:** Typed: `/ck:cards`. The cost line and a Robin chip. Cut to the review page of draft issues, and `file`. Then, after a fix merges, the bug's `to verify` label. Typed: `/ck:cards verify`. The table of bugs, a chip, and the result: one bug `verified`, one re-opened with Robin's note.

**Narration:** Robin tests with journey cards: written walks through what a person does, like booking a repair. Slash ck colon cards puts up a chip for a Robin session that runs them, and each fault becomes a draft report you send to GitHub with one word. When a fix merges, its bug is marked to verify. Cards verify re-runs exactly the cards behind those bugs. Each is marked verified, or re-opened with what Robin saw.

### Scene 27. What it cost (0:25, clock 17:10)

**On screen:** Typed: `/ck:cost`. The cost table, a row per persona and a column per kind of token, with dollars. Then `/ck:cost history`.

**Narration:** Slash ck colon cost shows what this session has cost, by persona and in dollars. Cost history lists each pull request's cost.

### Scene 28. How ck itself updates (0:30, clock 17:40)

**On screen:** The release notes page, `RELEASES.md`, with its table of versions.

**Narration:** ck ships new versions often, and every one is in the release notes. Each new version goes out to a few test projects first and is tried there. The regular version, the one you install, moves only after that.

### Scene 29. Close (0:20, clock 18:00)

**On screen:** `/ck:next` typed once more, then the README's "Prompt smarter. Your team does the rest."

**Narration:** That is the whole cycle: an idea, a name, checked documents, an approved plan, built stage by stage, merged on your word, and tested by Robin. Whenever you are unsure, type slash ck colon next.

---

**Total running time: 18:00.**
