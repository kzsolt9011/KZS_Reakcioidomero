import random
import statistics
import time
import tkinter as tk


def kzs_osszesites(meresek):
    if not meresek:
        return "Még nincs érvényes mérés."
    atlag = statistics.mean(meresek)
    median = statistics.median(meresek)
    szoras = statistics.pstdev(meresek)
    return f"Átlag: {atlag:.0f} ms   ·   Medián: {median:.0f} ms   ·   Szórás: {szoras:.0f} ms"


class KZSReakciomero:
    def __init__(self, root):
        self.root = root
        self.meresek = []
        self.idozito = None
        self.jel_ideje = None
        root.title("Reakcióidőmérő")
        tk.Label(root, text="Reakcióidőmérő", font=("Arial", 20, "bold")).pack(pady=(16, 4))
        tk.Label(root, text="Indíts egy kört, majd kattints a mezőre, amikor megjelenik a MOST felirat!").pack(padx=16)
        self.mezo = tk.Label(root, text="Indításra kész", bg="#34445b", fg="white",
                             font=("Arial", 18, "bold"), height=3)
        self.mezo.pack(fill="x", padx=16, pady=12)
        self.mezo.bind("<ButtonPress-1>", self.kzs_kattintas)
        self.inditogomb = tk.Button(root, text="Kör indítása", command=self.kzs_inditas)
        self.inditogomb.pack()
        self.naplo = tk.Listbox(root, height=5)
        self.naplo.pack(fill="x", padx=16, pady=10)
        self.osszesito = tk.Label(root, text=kzs_osszesites(self.meresek))
        self.osszesito.pack(pady=(0, 14))

    def kzs_inditas(self):
        self.inditogomb.config(state="disabled")
        self.mezo.config(text="Várj a jelre…", bg="#765019")
        self.idozito = self.root.after(random.randint(1500, 4000), self.kzs_jelzes)

    def kzs_jelzes(self):
        self.idozito = None
        self.mezo.config(text="MOST! Kattints ide!", bg="#17623e")
        self.mezo.update_idletasks()
        self.jel_ideje = time.perf_counter()

    def kzs_kattintas(self, esemeny):
        if self.idozito is not None:
            self.root.after_cancel(self.idozito)
            self.idozito = None
            uzenet = "Túl korán! Indíts új kört."
        elif self.jel_ideje is not None:
            eltelt_ms = (time.perf_counter() - self.jel_ideje) * 1000
            self.jel_ideje = None
            self.meresek.append(eltelt_ms)
            uzenet = f"Reakcióidő: {eltelt_ms:.0f} ms"
            self.naplo.insert("end", f"{len(self.meresek)}. mérés   ·   {eltelt_ms:.0f} ms")
            self.naplo.see("end")
            self.osszesito.config(text=kzs_osszesites(self.meresek))
        else:
            return
        self.mezo.config(text=uzenet, bg="#34445b")
        self.inditogomb.config(state="normal")
