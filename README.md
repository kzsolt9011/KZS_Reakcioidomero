Hallgató adatai

Név: Kovács Zsolt  
Neptunkód: K8G2NL

Feladat leírása

A program ezredmásodpercben méri, mennyi idő telik el a jelzés megjelenése és a felhasználó kattintása között. Minden érvényes kör után megjeleníti a mért időt, és kiszámítja az addigi eredmények átlagát, mediánját és szórását.

Felhasználói leírás

A futtatáshoz Python 3 és működő Tkinter szükséges. A program a Pythonhoz tartozó modulokat használja. Windows alatt nyiss parancssort abban a mappában, ahol a `main.py` és a `kzs_reakcio.py` található, majd indítsd el a programot a `py main.py` paranccsal.

Kattints a **Kör indítása** gombra. Rövid, véletlenszerű várakozás után a mező zöldre vált, és megjelenik a **MOST! Kattints ide!** felirat. Ekkor kattints a zöld mezőre. A reakcióidőd bekerül a mérési listába, és frissül az összesítés. Ha a jelzés előtt kattintasz, a program érvényteleníti a kört. A **Kör indítása** gombbal újra próbálkozhatsz.

Modulok

- Indítómodul: `main.py`
- Saját modul: `kzs_reakcio.py`
- Tanult grafikai modul: `tkinter`
- Bemutatott modul: `statistics`
- További modulok: `random`, `time`

Függvények

- Saját függvény: `kzs_osszesites()`
- A `statistics` modul függvényei: `mean()`, `median()`, `pstdev()`
- A `random` modul függvénye: `randint()`
- A `time` modul függvénye: `perf_counter()`

Osztályok és metódusok

- Saját osztály: `KZSReakciomero`
- Saját osztály metódusai: `__init__()`, `kzs_inditas()`, `kzs_jelzes()`, `kzs_kattintas()`
- Tkinter-osztályok: `Tk`, `Label`, `Button`, `Listbox`
- Tkinter-metódusok: `title()`, `pack()`, `config()`, `bind()`, `after()`, `after_cancel()`, `update_idletasks()`, `insert()`, `see()`, `mainloop()`