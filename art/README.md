# The pictures on my profile

Every picture on [my profile](https://github.com/sahandmusanezhad) is drawn by the Python in this folder: the city, the mountain, the car and the lettering are all computed, then written out as animated SVG.

```bash
pip install -r art/requirements.txt
python3 art/build.py
```

The drive through my last 12 months is the exception: [Commit Cruise](https://github.com/sahandmusanezhad/commit-cruise), an action I made for any profile, draws it on GitHub Actions every day with the same mountain and car.

A few things that made it work:

- The windows in the letter towers are placed by testing each one against the shape of the letter, so none is cut off by an edge.
- Mount Sahand is a small terrain mesh. Each facet gets its colour from the angle it makes with the light, and snow from its height.
- Glows are gradients and neon is stacked strokes, with no blur filters. Every scene holds 60 frames a second in Chromium, even without a graphics card.
- An SVG shown as an image cannot load fonts, so all text is shaped with HarfBuzz and drawn as outlines.

## Credits

- Lettering: [Big Shoulders](https://github.com/xotypeco/big_shoulders) and [Barlow](https://github.com/jpt/barlow), both under the SIL Open Font License ([Big Shoulders](licenses/big-shoulders-OFL.txt), [Barlow Condensed](licenses/barlow-condensed-OFL.txt)).
- Tool logos: [Simple Icons](https://simpleicons.org) (CC0), and Playwright's from [Devicon](https://devicon.dev) ([MIT](licenses/devicon-MIT.txt)). The logos belong to their owners.
