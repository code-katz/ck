# /ck:issue templates

Sets up the current repository for `/ck:issue` and `/ck:cards`: its issue forms, its two check labels, and a list of what to add in GitHub's settings. It shows every change first and writes nothing until the author says `write`. It never commits; the project's own branch and pull request do that.

1. Run `gh repo view --json nameWithOwner --jq .nameWithOwner`. If it fails, say "This folder is not a GitHub repository." and stop.
2. From the repository's top folder, run `python3 "${CLAUDE_PLUGIN_ROOT}/skills/issue/templates.py"`. It writes nothing, and prints one line per change:
   - `write <path>`: ck's bug, feature or task form (`forms/` beside this file), for a kind the repository has no form for.
   - `add Test case to <path>`: a required Test case input at the end of a bug form that has none. Nothing else in that form changes.
   - `label <name>`: `to verify` or `verified`, when missing.
   - `settings: ...`: a Bug, Feature or Task issue type, or the Test Case issue field, the repository lacks. These are added in GitHub's settings, not here.
   - `note: ...`: a bug template that is not a form, left as it is.
3. Show the author each `write` file in full and, for each `add`, the lines it adds (the `test_case` input in `forms/bug.yml`), in code blocks, then the label lines and the settings lines as they are. End with one line: "Say `write`, or say what to change."
4. Only the bare word `write` writes. Run the same command with `write` after it, and show what it prints. Then say the files are not committed, and list the `settings:` lines once more as what is left for the author to do in GitHub.

It never overwrites a form and never changes one beyond the Test case input. When the author asks for a change to ck's form before writing, write that kind's file by hand from `forms/` with the change, and run the command for the rest; the command skips a kind that now has a form.
