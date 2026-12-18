# Agent smoke test

This draft pull request verifies that the local agent can submit changes to GitHub and that the dashboard can display the resulting diff.

## Verify the workflow

1. Confirm this draft pull request targets the repository's default branch.
2. Open **Files changed** and confirm that this Markdown file is the only file listed.
3. Open the local agent dashboard, expand this pull request, and compare the file diff with GitHub.

## Expected result

The draft PR contains only this file, and the dashboard shows the same GitHub link and file diff.
