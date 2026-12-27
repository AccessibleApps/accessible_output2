# Goal
Improve CI: test the package on Windows, where nearly every output runs, and audit the workflows with zizmor.

Plan: "improve CI for the packages you can with your own prs and merge them"
- [x] Run zizmor on the workflows and Dependabot file: `uvx zizmor@1.33.1 .` Done when it reports no findings. Evidence: "No findings to report" (offline audits only).
- [x] Run the Windows job's DLL check, import and tests on Python 3.8 and 3.13: `python -m unittest discover -s tests -v` Done when all pass on both. Evidence: six DLLs in the wheel, eight Windows outputs imported, 12 tests OK on each.
- [x] Commit: `git commit` Done when `git status --short` is empty. | Evidence: `git status --short` printed nothing after the commit.
- [x] Test-merge against open PRs 21, 28, 31, 32 and 33: `git merge-tree --write-tree HEAD <pr head>` Done when each result is known. | Evidence: all five merge cleanly.
- [ ] Hosted run, after the lead opens the PR: `gh pr checks <n> --watch` Done when the Windows and zizmor jobs are green.

# State
Windows and zizmor jobs added to python-package.yml; the pull_request trigger covers PRs to any base branch; Dependabot also updates GitHub Actions pins. The local 3.8 run was 32-bit and the 3.13 run 64-bit.

# Decisions and why
- Python 3.8 is the lowest version the existing Linux and macOS jobs test (setup.py has no python_requires). It resolves to pywin32 311; pywin32 312 has no 3.8 wheel.
- The Windows job imports accessible_output2.outputs but creates no output, because some constructors load DLLs or start COM objects, and the sapi4 one speaks.
- sapi4 is not covered: outputs/__init__.py does not import it.
- The new jobs sit before the macos job, whose end PR 28 changes.

# Surprises
zizmor-action audits the whole repository by default, so it also checks dependabot.yml and requires a cooldown on each entry there.

# Next step
The lead opens the PR and reads the hosted results.
