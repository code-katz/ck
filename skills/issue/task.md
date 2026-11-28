# A task with no task form

Read by `/ck:issue` step 2 when the report is a task and `.github/ISSUE_TEMPLATE/` has no task form. Every other step stays as it is.

1. **Title:** starts with `(task) `, then what to do in a few plain words.
2. **Type:** Task when the repository has it; none otherwise.
3. **Headings,** in this order, each written as GitHub does (`### <heading>`, a line, the answer):
   - `What to do`: the work, plainly enough that someone else could start it.
   - `Why`: what it is for, from the report.
   - `Done when`: how anyone can tell it is finished.
   - `Where`: only when the report names a place (a screen, a file, a part of the product); otherwise leave the heading out.
4. **Labels:** a priority label only when the author names one or a label's description plainly fits; never guess one. Other labels by `/ck:issue` step 6's rule.
5. **No Test case,** neither the line nor the field: only bugs carry one.
6. **One line in the draft's header,** under `Labels:`: `No task form here; plain headings used.` It sits above the `---` line, so it is never filed.
