Publish all pending changes to GitHub. Follow these steps exactly:

1. Run `git status` and show me what's changed.
2. If there is nothing to commit, say so and stop.
3. Ask me to confirm the commit message before committing. Suggest one based on what's changed.
4. Once I confirm, stage only the relevant files (never `git add -A` — add by name).
5. Commit with the agreed message.
6. Push to `origin master` using `git push origin master`.
7. Confirm with the commit hash and a link to https://github.com/Gurmitsc/cccl-lon9-katas

If $ARGUMENTS is provided, use it as the commit message without asking.
