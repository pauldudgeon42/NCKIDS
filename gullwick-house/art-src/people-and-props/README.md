# People and props

Every guest, clue, tool, treasure and hiding place in the game is a small 3D model, rendered with Blender and finished with painted shading and ink lines. These scripts build them.

| File | What it holds |
| --- | --- |
| `human.py`, `people.py`, `people2.py` | The cast: bodies, clothes, hair and poses |
| `props.py`, `props1.py` to `props4.py`, `dog.py` | Tools, treasures, marks, letters, timers, secrets, reasons and Biscuit |
| `pk.py`, `ptex.py`, `pfurn.py`, `prooms.py` | Shapes, materials, textures and furniture the props share |
| `finish.py` | Turns a render into the painted, inked look |
| `shoot.py`, `sheet.py`, `export.py`, `ui.py` | Rendering, contact sheets, and the small files the game loads |

To run them, put them in a folder called `src` and give Python the `bpy`, `numpy`, `opencv-python`, `scipy` and `pillow` packages.

- One guest at full size: `FINE=3 python src/shoot.py sable --big`
- One prop at full size: `python src/props.py lantern --big`
- Copy the results into the game: `python src/export.py path/to/gullwick-house`

The bodies start from [MakeHuman](http://www.makehumancommunity.org/) 1.1.1, unpacked into `deb/x/usr/share/makehuman/data/` beside `src`. Its makers have released its bundled graphical assets under CC0. None of its files are in this project, only pictures made with them.
