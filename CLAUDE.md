# Working in this repository

This is Sahand's GitHub profile: `README.md`, the pictures in `assets/`, the
Python in `art/` that draws them, and the *Commit Cruise* workflow that redraws
the drive through the last 12 months on the `commit-cruise` branch every day.

## Every task ends in a merged pull request

The owner wants each change to land as a merged pull request from the owner's
account, so that every one counts on the profile. Never push straight to `main`:

1. Commit on a branch.
2. Push it and open a pull request into `main` that says what changed and why.
3. Merge it with a merge commit (not squash or rebase) once its *Checks* run
   (the rules below that a test can check, that every action is pinned, and that
   `assets/` is what `art/` draws) has passed. Run them yourself first:
   `python3 .github/scripts/test_pictures.py`,
   `python3 .github/scripts/test_workflows.py` and `python3 art/build.py --check`.
4. After a merge that changes `commit-cruise.yml`, confirm the *Commit Cruise* run
   on `main` succeeded. No other merge starts a run.

The `finish-with-pr` skill has the exact steps. Reply to the owner in Persian.

## The workflow's actions are pinned

Each action in `.github/workflows/` is pinned to the full commit its release tag
pointed at, with the release named in a comment beside it, so a moved tag cannot
change what runs here (*Commit Cruise* can push to this repository). *Checks*
fails on one that is not, or on one release with two hashes
(`test_workflows.py`). To bump one, change it in every workflow that uses it:
look the new tag up with `git ls-remote https://github.com/OWNER/REPO refs/tags/TAG
'refs/tags/TAG^{}'` (an annotated tag also lists a `^{}` line; use that
commit), then change the hash and the comment together.

## The pictures are drawn by code

Never edit an SVG in `assets/` by hand. Change the scene in `art/`, run
`python3 art/build.py` (after `pip install -r art/requirements.txt`), look at the
result in a browser, and commit the code and the SVG together. *Checks* fails when
they differ.

The page is one night drive, and each thing in it stands for something real:
Sahand is a mountain, CARO is cars, SorinFlow is homes.

| File in `art/` | What it draws |
|---|---|
| `hero.py` | the banner: SAHAND as towers, MUSANEZHAD in neon, Mount Sahand, the red coupe |
| `plates.py` | the three number-plate links |
| `driver.py`, `sahand.py` | Sahand at the wheel; the portrait itself is `sahand.py` |
| `posters.py` | the CARO and SorinFlow film posters, shown side by side at 50% |
| `spec.py`, `logos.json` | the toolbox as a blueprint; the README's table names the tools |
| `end.py` | the closing shot, a link to the owner's email |
| `avatar.py` | the profile picture; `assets/avatar.png` is this SVG at 1000px, and only the owner can upload it |
| `night.py`, `car.py` | the palette, sky, mountain and car every scene shares |
| `world.py`, `lettering.py` | letter towers, neon, and text as outlines |

The drive is not drawn here. *Commit Cruise* runs the owner's public action of the
same name (`sahandmusanezhad/commit-cruise`), which has its own copy of the
mountain and the car: change the drive there, release it, then bump the action here.

Rules every picture keeps. `test_pictures.py` checks the ones a test can see (English
only, no `<text>`, no filters, a still version, `alt` text); the rest are yours to keep:

- **English only**: no Persian script in any SVG, `alt` text or the README (the
  owner's choice, 2026-12-06).
- **Only CARO and SorinFlow** are shown as projects, and the anime portrait stays
  (the owner's choices). The drive links to the action that draws it, the owner's
  public `commit-cruise` (the owner's choice, 2026-12-23).
- **No `<text>`.** An SVG in an `<img>` cannot load a font, so words are outlines,
  through `lettering.py`. The faces are Big Shoulders (names, titles, the
  headline figure) and Barlow Condensed (everything else).
- **No filters.** The browser repaints the whole picture on every frame: the
  banner before this one had blurs and ran at 42 frames a second where these run
  at 60 (Chromium without a graphics card, 2026-12-22). A glow is a radial
  gradient that eases to nothing (`car.glow`), neon is stacked strokes
  (`world.neon`).
- **The still frame is complete.** Without animation (`prefers-reduced-motion`)
  everything is there and readable, so an animation starts from a hidden state in
  its keyframes and never in the element itself.
- **Link only to what a visitor can open.** CARO's repository is private and
  stays so (the owner's choice, 2026-12-22), so the page links to its live site.
  SorinFlow's is public, and its plate, poster and link open the first page of its
  live demo, not the panel behind it (the owner's choice, 2026-12-26). Check any
  new link to a repository without a login first.
- **Figures that change stay out of the pictures.** They go in the README's text,
  or in the drive, which is redrawn every day.
- The README's `alt` text says what each picture shows. Change the two together.
