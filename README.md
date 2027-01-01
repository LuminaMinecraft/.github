# Lumina on GitHub

[View the organization](https://github.com/LuminaMinecraft) · [Edit the profile](profile/README.md)

## Pixel art

![Lumina above the observatory](assets/lumina.png)

The rocket flies on a 120 × 68 pixel grid. [The renderer](art/render.py) places each frame of [the original loop](art/orbit.gif) over a seeded night sky and scales the scene up with nearest-neighbor sampling. The opening frame doubles as the reduced-motion banner.

To redraw the valley or the release icons, edit the renderer and run these commands from the repository root with Python 3.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install Pillow
.venv/bin/python art/render.py
```

Commit the updated [assets](assets/) alongside the source. Check both diagram palettes and the still frame before publishing. The profile uses absolute asset URLs so it works on the organization overview.

## Community defaults

[Contributing](CONTRIBUTING.md), [security reporting](SECURITY.md), [issue forms](.github/ISSUE_TEMPLATE/) and the [pull request template](.github/PULL_REQUEST_TEMPLATE.md) are shared defaults. Individual repositories can supply their own versions.
