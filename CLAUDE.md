# Working in this repository

This is Sahand's GitHub profile: `README.md`, the SVGs in `assets/`, and the
*Profile assets* workflow that rebuilds the stats card and the snake on the
`output` branch.

## Every task ends in a merged pull request

The owner wants each change to land as a pull request he opened and merged,
so that every one counts on his profile. Never push straight to `main`:

1. Commit on a branch.
2. Push it and open a pull request into `main` that says what changed and why.
3. Merge it with a merge commit (not squash or rebase) once any checks pass.
4. After the merge, confirm the *Profile assets* run on `main` succeeded.

The `finish-with-pr` skill has the exact steps. Reply to the owner in Persian.

## The workflow's actions are pinned

Each action in `.github/workflows/profile.yml` is pinned to the full commit
its release tag pointed at, with the release named in a comment beside it, so
a moved tag cannot change a job that can push here. To bump one, look the new
tag up with `git ls-remote https://github.com/OWNER/REPO refs/tags/TAG
'refs/tags/TAG^{}'` (an annotated tag also lists a `^{}` line; use that
commit), then change the hash and the comment together.

## The SVGs draw their text as outlines

There is no `<text>` in `assets/`: every word is a `<path>`, so changing a
figure or a line means redrawing that path in the same lettering.

- The figures on `card-caro.svg` and `card-sorinflow.svg` are Unbounded Bold
  (`@fontsource/unbounded`, weight 700) at 30px on the baseline y=330, kerned
  (HarfBuzz reproduces the spacing).
- The terminal in `about.svg` uses the JetBrains Mono atlas in
  `.github/scripts/profile_stats.py` (`ATLAS["m5"]`): commands at 17px, their
  output at 16px, from x=534.4 on baselines 28px apart. A command types itself
  out through a clip rect 10.2px wide per character plus 6, with `steps()` set
  to its length.

Before replacing a path, redraw the text already there the same way and check
that it lands on the old path; then draw the new text from the same origin.
Change nothing else in the file, and keep the README's `alt` text saying what
the image shows.
