# Working in this repository

This is Sahand's GitHub profile: `README.md`, the SVGs in `assets/`, and the
*Profile assets* workflow that rebuilds the stats card and the snake on the
`output` branch.

## Every task ends in a merged pull request

The owner wants each change to land as a pull request he opened and merged,
so that every one counts on his profile. Never push straight to `main`:

1. Commit on a branch.
2. Push it and open a pull request into `main` that says what changed and why.
3. Merge it with a merge commit (not squash or rebase) once its *Checks* run
   (the stats card's tests and a demo card) has passed. Run the tests yourself
   first: `python3 .github/scripts/test_profile_stats.py`.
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

The profile is in English only: no Persian script in any SVG, `alt` text or
the README (the owner's choice, 2026-12-06).

The lettering: Inter Display (Black for the name, Bold for the section titles,
ExtraBold for figures), Instrument Serif Italic (`@fontsource/instrument-serif`)
for the one accent word in a line, Inter for prose and JetBrains Mono for
labels and the terminal. Shapes are HarfBuzz's, kerned.

- The figures on `card-caro.svg` and `card-sorinflow.svg` are Inter Display
  ExtraBold at 38px on the baseline y=350, kerned. Each glyph is its own
  `<path>` in a `<g class="dg">` (they slide up one after another) inside a
  clip rect from 4px left of the figure, 8px wider than it, y=306, 54 high.
  The first figure starts at x=60; each next one at the previous figure's x
  plus the wider of it and its label, plus 44.
- The terminal in `about.svg` is JetBrains Mono, the same shapes as the atlas
  in `.github/scripts/profile_stats.py` (`ATLAS["m5"]` is the Medium): the
  prompt `❯` in Bold at 17px from x=514, commands in Medium at 17px and output
  in Medium at 16px from x=534.4 (the name and the motto in SemiBold), on
  baselines from y=124, 28px apart. A command types itself out through a clip
  rect from x=532.4, 10.2px wide per character plus 6, with `steps()` set to
  its length.
- The live stats card's figures are `ATLAS["num"]`: Inter Display ExtraBold
  with tabular digits.

Before replacing a path, redraw the text already there the same way and check
that it lands on the old path; then draw the new text from the same origin.
Change nothing else in the file, and keep the README's `alt` text saying what
the image shows.
