# Zdroj hry Strait of Hormuz
- `hra.src.html` je hra bez obrázků (pravidla, ovládání, voda). Upravuj ji, ne `../index.html`.
- `snimky/` jsou hotové 3D snímky. Sestavení: `python pack.py snimky hra.src.html ../index.html` (potřebuje numpy a pillow).
- Nové vykreslení (bpy 5.3.1, Python 3.13): `rs.py` lodě, `rt.py` věže, `dron.py` odpalovač a dron, `trees.py` stromy, `layers.py grassA|grassB|sand|bed|objs` povrchy, kameny, domky a letadlo (terrain.py je jen zdroj materiálů), `man.py` záškodníci, `flag.py` vlajka (potisk `vlajka.png`), `fx.py` výbuchy. Cesty ve skriptech míří na /home/user/r.
