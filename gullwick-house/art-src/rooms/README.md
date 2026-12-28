# Rooms

The eight rooms and the title scene are 3D sets, rendered with Blender and finished with painted shading and ink lines. These scripts build them.

| File | What it holds |
| --- | --- |
| `rooms.py`, `things.py` | The rooms, and everything that stands in them |
| `kit.py`, `furn.py`, `mats.py`, `tex.py` | Shapes, furniture, materials, wallpapers and signs |
| `age.py` | Dust, grime, cobwebs, puddles, peeling paper and fallen plaster |
| `stage.py`, `roomshot.py`, `crop.py` | Camera and test pictures |
| `develop.py`, `oidn.py` | Turns a render into the painted look, one picture for each set of lamps |
| `finals.py` | The finished pictures, the cut-outs for each variation, and `js/rooms.js` |

They also need `human.py`, `finish.py` and the finished faces from `../people-and-props`, and Python with `bpy`, `numpy`, `opencv-python`, `OpenEXR` and `pillow`. Set `GULLWICK_ART` to a working folder with room for about 5 GB.

1. `python finals.py render library` makes the main picture.
2. `python finals.py variants library` makes the variations. Each one only photographs the part of the room that changes.
3. `python finals.py save library` writes the small files the game loads into `img/rooms`.
4. `python finals.py manifest` rewrites `js/rooms.js`.

Every set of lamps is rendered apart from the others, so the game can dim, flicker or switch off one set and its shadows go with it. `js/lights.js` does that part.
