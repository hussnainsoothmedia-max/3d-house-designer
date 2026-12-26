# Image sources

Every render, clay model and line drawing on the site comes from the Python files in this folder. They build the houses in Blender and render them with Cycles. The website does not need this folder to build or run.

| File | What it holds |
|---|---|
| `longwater.py` | Long Water House, its garden and its cameras |
| `scenes.py` | The other five projects |
| `kit.py` | Modeling helpers, materials, clay and line-drawing modes |
| `skies.py` | Day and dusk skies |
| `post.py` | Color grading and WebP export |

## Render again

Needs Linux or macOS, Python 3.13 and Node 22.

```bash
./setup.sh
```

```bash
SCALE=0.25 ./render.sh
```

Leave out `SCALE` for full size, which takes a few hours on four CPU cores. The last step overwrites the images in `src/assets/renders`, so keep drafts out of your commits.

## Third-party assets

- Furniture, fabrics and floor textures: [Poly Haven](https://polyhaven.com/license), CC0, through the npm package `fitout-assets`. Its `LICENSES.md` lists each author.
- Tree generator, bark and leaf textures: [`@dgreenheck/ez-tree`](https://github.com/dgreenheck/ez-tree), MIT.
