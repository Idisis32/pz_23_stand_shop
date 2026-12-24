import tkinter as tk
from tkinter import ttk, messagebox
from dataclasses import dataclass

# STAND SHOP — демонстрационный интернет-магазин мерча JoJo's Bizarre Adventure
# Запуск: python app.py
# Для реальных продаж подключите backend, базу данных и платёжную систему.

BG = "#171321"
PANEL = "#211D2C"
PANEL2 = "#2B2538"
PURPLE = "#A66BFF"
PURPLE_DARK = "#7544C8"
CREAM = "#F4EBDD"
MUTED = "#B8AEC8"
GOLD = "#E7B84B"
PINK = "#E78AB5"

PRODUCTS = [
    {"name": "Футболка Stardust Crusaders", "category": "Одежда", "price": 2490, "tag": "ХИТ",
     "desc": "Хлопковая футболка с графическим принтом по мотивам третьей части."},
    {"name": "Худи Golden Wind", "category": "Одежда", "price": 4990, "tag": "NEW",
     "desc": "Свободный крой, плотный материал и контрастная фиолетовая графика."},
    {"name": "Брелок Stand Arrow", "category": "Аксессуары", "price": 790, "tag": "LIMITED",
     "desc": "Акриловый брелок с дизайном в духе легендарной стрелы."},
    {"name": "Постер Joestar", "category": "Постеры", "price": 1290, "tag": "ART",
     "desc": "Постер формата A3 с оригинальной фанатской композицией."},
    {"name": "Шоппер Bizarre", "category": "Аксессуары", "price": 1490, "tag": "NEW",
     "desc": "Вместительная сумка-шоппер с комиксным оформлением."},
    {"name": "Набор стикеров", "category": "Аксессуары", "price": 490, "tag": "FAN FAV",
     "desc": "Набор виниловых стикеров для ноутбука, телефона и скетчбука."},
    {"name": "Коллекционный принт", "category": "Постеры", "price": 1790, "tag": "ART",
     "desc": "Плотная художественная печать с эффектом печатной манги."},
    {"name": "Кепка Stand User", "category": "Одежда", "price": 1990, "tag": "HOT",
     "desc": "Кепка с вышивкой и регулируемой застёжкой."},
]

class StandShop(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("STAND SHOP — JoJo Merch")
        self.geometry("1240x820")
        self.minsize(980, 680)
        self.configure(bg=BG)
        self.cart = {}
        self.category = "Все товары"
        self.search_var = tk.StringVar()
        self._style()
        self._build()
        self.render_products()

    def _style(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TCombobox", fieldbackground=PANEL2, background=PANEL2,
                        foreground=CREAM, arrowcolor=PURPLE)
        style.map("TCombobox", fieldbackground=[("readonly", PANEL2)],
                  foreground=[("readonly", CREAM)])

    def label(self, parent, text, size=10, color=CREAM, weight="normal", **kwargs):
        return tk.Label(parent, text=text, bg=kwargs.pop("bg", parent.cget("bg")),
                        fg=color, font=("Arial", size, weight), **kwargs)

    def button(self, parent, text, command, primary=True, width=None):
        b = tk.Button(parent, text=text, command=command, cursor="hand2",
                      bg=PURPLE if primary else PANEL2,
                      fg="#171321" if primary else CREAM,
                      activebackground=PURPLE_DARK if primary else "#403653",
                      activeforeground=CREAM if primary else CREAM,
                      relief="flat", bd=0, padx=16, pady=10,
                      font=("Arial", 10, "bold"), width=width)
        return b

    def _build(self):
        # Верхняя панель
        header = tk.Frame(self, bg=BG, padx=28, pady=18)
        header.pack(fill="x")
        brand = tk.Frame(header, bg=BG)
        brand.pack(side="left")
        self.label(brand, "STAND", 22, PURPLE, "bold").pack(side="left")
        self.label(brand, " SHOP", 22, CREAM, "bold").pack(side="left")
        self.label(brand, "  /  JOJO MERCH STORE", 9, MUTED).pack(side="left", pady=(8, 0))
        nav = tk.Frame(header, bg=BG)
        nav.pack(side="right")
        self.button(nav, "ГЛАВНАЯ", lambda: self.set_category("Все товары"), False).pack(side="left", padx=4)
        self.button(nav, "КАТАЛОГ", lambda: self.set_category("Все товары"), False).pack(side="left", padx=4)
        self.cart_btn = self.button(nav, "КОРЗИНА · 0", self.show_cart, True)
        self.cart_btn.pack(side="left", padx=(8, 0))

        # Герой-баннер
        hero = tk.Frame(self, bg=PANEL, padx=34, pady=26, highlightthickness=1,
                        highlightbackground="#45365D")
        hero.pack(fill="x", padx=28, pady=(0, 20))
        left = tk.Frame(hero, bg=PANEL)
        left.pack(side="left", fill="both", expand=True)
        self.label(left, "★  ОФИЦИАЛЬНО НЕОФИЦИАЛЬНЫЙ МЕРЧ ДЛЯ ФАНАТОВ", 9, GOLD, "bold").pack(anchor="w")
        self.label(left, "YOUR NEXT", 34, CREAM, "bold").pack(anchor="w", pady=(13, 0))
        self.label(left, "BIZARRE", 42, PURPLE, "bold").pack(anchor="w")
        self.label(left, "ADVENTURE.", 34, CREAM, "bold").pack(anchor="w")
        self.label(left, "Одежда • аксессуары • арт-принты", 11, MUTED).pack(anchor="w", pady=(10, 0))
        self.button(left, "СМОТРЕТЬ КОЛЛЕКЦИЮ  →",
                    lambda: self.set_category("Все товары")).pack(anchor="w", pady=(18, 0))
        art = tk.Frame(hero, bg="#302342", width=290, height=205)
        art.pack(side="right", padx=(20, 0))
        art.pack_propagate(False)
        canvas = tk.Canvas(art, bg="#302342", highlightthickness=0)
        canvas.pack(fill="both", expand=True)
        canvas.create_oval(55, 10, 245, 200, fill="#7544C8", outline=GOLD, width=3)
        canvas.create_text(150, 88, text="JOJO", fill=CREAM, font=("Arial Black", 30, "bold"))
        canvas.create_text(150, 126, text="奇妙な冒険", fill=GOLD, font=("Arial", 15, "bold"))
        canvas.create_text(150, 165, text="STAND SHOP / 2026", fill=CREAM, font=("Arial", 8, "bold"))

        # Панель каталога
        toolbar = tk.Frame(self, bg=BG, padx=28)
        toolbar.pack(fill="x", pady=(0, 12))
        self.label(toolbar, "ВЫБЕРИ СВОЙ СТЕНД", 17, CREAM, "bold").pack(side="left")
        search = tk.Entry(toolbar, textvariable=self.search_var, bg=PANEL2, fg=CREAM,
                          insertbackground=CREAM, relief="flat", font=("Arial", 10), width=27)
        search.pack(side="right", ipady=9, padx=(10, 0))
        search.insert(0, "")
        search.bind("<KeyRelease>", lambda e: self.render_products())
        self.label(toolbar, "⌕", 15, PURPLE).pack(side="right")

        body = tk.Frame(self, bg=BG, padx=28)
        body.pack(fill="both", expand=True)
        sidebar = tk.Frame(body, bg=BG, width=175)
        sidebar.pack(side="left", fill="y", padx=(0, 20))
        sidebar.pack_propagate(False)
        self.label(sidebar, "КАТЕГОРИИ", 9, MUTED, "bold").pack(anchor="w", pady=(4, 12))
        for cat in ["Все товары", "Одежда", "Аксессуары", "Постеры"]:
            self.button(sidebar, cat, lambda c=cat: self.set_category(c),
                        primary=False).pack(fill="x", pady=4)
        self.label(sidebar, "ПОДБОРКА", 9, MUTED, "bold").pack(anchor="w", pady=(25, 10))
        self.label(sidebar, "✦ Новинки\n✦ Фанатские фавориты\n✦ Арт-коллекция",
                   10, CREAM, justify="left", lineSpacing=8).pack(anchor="w")

        self.products_area = tk.Frame(body, bg=BG)
        self.products_area.pack(side="left", fill="both", expand=True)
        self.footer = tk.Frame(self, bg=PANEL, padx=28, pady=12)
        self.footer.pack(fill="x", side="bottom")
        self.label(self.footer, "STAND SHOP  ·  МЕРЧ ДЛЯ ТЕХ, КТО ВЫБИРАЕТ СВОЙ ПУТЬ",
                   8, MUTED).pack(side="left")
        self.label(self.footer, "ДЕМО-ПРОЕКТ  •  ЦЕНЫ В ₽", 8, GOLD).pack(side="right")

    def set_category(self, category):
        self.category = category
        self.render_products()

    def render_products(self):
        for widget in self.products_area.winfo_children():
            widget.destroy()
        query = self.search_var.get().strip().lower()
        filtered = [p for p in PRODUCTS
                    if (self.category == "Все товары" or p["category"] == self.category)
                    and (query in p["name"].lower() or query in p["category"].lower())]
        self.label(self.products_area, f"{self.category.upper()}  /  {len(filtered)} ПОЗИЦИЙ",
                   9, MUTED, "bold").pack(anchor="w", pady=(2, 10))
        grid = tk.Frame(self.products_area, bg=BG)
        grid.pack(fill="both", expand=True)
        for i, product in enumerate(filtered):
            card = tk.Frame(grid, bg=PANEL, padx=12, pady=12,
                            highlightthickness=1, highlightbackground="#3A304A")
            card.grid(row=i // 3, column=i % 3, sticky="nsew", padx=6, pady=6)
            grid.grid_columnconfigure(i % 3, weight=1, uniform="cards")
            grid.grid_rowconfigure(i // 3, weight=1)
            art = tk.Canvas(card, height=112, bg="#302342", highlightthickness=0)
            art.pack(fill="x")
            art.create_rectangle(12, 12, 95, 98, outline=PURPLE, width=2)
            art.create_oval(145, 12, 230, 98, outline=GOLD, width=2)
            art.create_text(53, 55, text="S", fill=CREAM, font=("Arial Black", 36, "bold"))
            art.create_text(187, 55, text="★", fill=PURPLE, font=("Arial", 36, "bold"))
            art.create_text(120, 104, text=product["tag"], fill=GOLD, font=("Arial", 8, "bold"))
            self.label(card, product["category"].upper(), 8, PURPLE, "bold").pack(anchor="w", pady=(10, 3))
            self.label(card, product["name"], 11, CREAM, "bold", wraplength=220,
                       justify="left").pack(anchor="w")
            self.label(card, product["desc"], 8, MUTED, wraplength=220,
                       justify="left").pack(anchor="w", pady=(5, 9))
            bottom = tk.Frame(card, bg=PANEL)
            bottom.pack(fill="x", side="bottom")
            self.label(bottom, f'{product["price"]:,} ₽'.replace(",", " "), 13, CREAM, "bold").pack(side="left")
            self.button(bottom, "В КОРЗИНУ +",
                        lambda p=product: self.add_to_cart(p), True).pack(side="right")
        if not filtered:
            self.label(self.products_area, "Ничего не найдено. Попробуй другой запрос.",
                       11, MUTED).pack(pady=30)

    def add_to_cart(self, product):
        self.cart[product["name"]] = self.cart.get(product["name"], 0) + 1
        self.update_cart_button()

    def update_cart_button(self):
        count = sum(self.cart.values())
        self.cart_btn.config(text=f"КОРЗИНА · {count}")

    def show_cart(self):
        win = tk.Toplevel(self)
        win.title("Корзина — STAND SHOP")
        win.geometry("520x520")
        win.configure(bg=BG)
        self.label(win, "ТВОЯ КОРЗИНА", 20, CREAM, "bold", bg=BG).pack(anchor="w", padx=22, pady=20)
        content = tk.Frame(win, bg=BG)
        content.pack(fill="both", expand=True, padx=22)
        total = 0
        if not self.cart:
            self.label(content, "Пока пусто. Добавь что-нибудь из каталога!",
                       11, MUTED, bg=BG).pack(anchor="w", pady=20)
        else:
            for name, qty in list(self.cart.items()):
                product = next(p for p in PRODUCTS if p["name"] == name)
                row = tk.Frame(content, bg=PANEL, padx=12, pady=10)
                row.pack(fill="x", pady=5)
                self.label(row, f"{name}\n{qty} × {product['price']:,} ₽".replace(",", " "),
                           10, CREAM, bg=PANEL, justify="left").pack(side="left")
                self.button(row, "−", lambda n=name: self.change_qty(n, -1, win),
                            False).pack(side="right", padx=3)
                self.button(row, "+", lambda n=name: self.change_qty(n, 1, win),
                            True).pack(side="right", padx=3)
                total += qty * product["price"]
        self.label(win, f"ИТОГО: {total:,} ₽".replace(",", " "),
                   16, GOLD, "bold", bg=BG).pack(anchor="e", padx=22, pady=15)
        self.button(win, "ОФОРМИТЬ ЗАКАЗ", lambda: messagebox.showinfo(
            "Демо-магазин", "Это демонстрационная корзина. Для приёма заказов подключите backend."),
            True).pack(fill="x", padx=22, pady=(0, 20))

    def change_qty(self, name, delta, window):
        new_qty = self.cart.get(name, 0) + delta
        if new_qty <= 0:
            self.cart.pop(name, None)
        else:
            self.cart[name] = new_qty
        self.update_cart_button()
        window.destroy()
        self.show_cart()


if __name__ == "__main__":
    StandShop().mainloop()
