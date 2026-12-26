"""Visual components shared by the desktop application."""
from pathlib import Path
import tkinter as tk
from tkinter import ttk
import webbrowser

BG = "#100d10"
CARD = "#1d1519"
TEXT = "#f5e9ec"
MUTED = "#c2aeb5"
ACCENT = "#ff6179"
PANEL = "#160f13"


def theme(app):
    app.configure(bg=BG)
    app.option_add("*TCombobox*Listbox.background", CARD)
    app.option_add("*TCombobox*Listbox.foreground", TEXT)
    app.option_add("*TCombobox*Listbox.selectBackground", "#792638")
    style = ttk.Style(app)
    style.theme_use("clam")
    style.configure(".", font=("Segoe UI", 10), background=BG, foreground=TEXT)
    style.configure("TFrame", background=BG)
    style.configure("Card.TFrame", background=CARD, bordercolor="#59303c", relief="solid", borderwidth=1)
    style.configure("CardBody.TFrame", background=CARD, borderwidth=0, relief='flat')
    style.configure("TLabel", background=BG, foreground=TEXT)
    style.configure("Title.TLabel", font=("Segoe UI", 23, "bold"), foreground=TEXT)
    style.configure("Hint.TLabel", foreground=MUTED, font=("Segoe UI", 10))
    style.configure("Watermark.TLabel", foreground=ACCENT, font=("Segoe UI", 9))
    style.configure("Card.TLabel", background=CARD)
    style.configure("CardTitle.TLabel", background=CARD, font=("Segoe UI", 12, "bold"))
    style.configure("CardHint.TLabel", background=CARD, foreground=MUTED, font=("Segoe UI", 9))
    style.configure("TButton", padding=(15, 9), background="#321821", foreground=TEXT, bordercolor="#59303c", focuscolor=ACCENT)
    style.map("TButton", background=[("active", "#532034"), ("pressed", "#702339"), ("disabled", "#24171c")], foreground=[("disabled", "#88747c")])
    style.configure("Accent.TButton", background="#e54a61", bordercolor="#ff6179", foreground="#160a0e", font=("Segoe UI", 10, "bold"))
    style.map("Accent.TButton", background=[("active", "#ff8295"), ("disabled", "#463039")])
    style.configure("Nav.TButton", background=PANEL, borderwidth=0, padding=(14, 11), anchor="w", font=("Segoe UI", 11))
    style.configure("ActiveNav.TButton", background="#792638", foreground=TEXT, bordercolor=ACCENT, padding=(14, 11), anchor="w", font=("Segoe UI", 11, "bold"))
    style.map("ActiveNav.TButton", background=[("active", "#923248")])
    style.configure("Side.TFrame", background=PANEL)
    style.configure("Side.TLabel", background=PANEL, foreground=MUTED, font=("Segoe UI", 9, "bold"))
    style.configure("Brand.TLabel", background=PANEL, foreground=TEXT, font=("Segoe UI", 22, "bold"))
    style.configure("BrandAccent.TLabel", background=PANEL, foreground=ACCENT, font=("Segoe UI", 10, "bold"))
    style.configure("TEntry", fieldbackground="#28171e", foreground=TEXT, insertcolor=TEXT, bordercolor="#59303c", padding=8)
    style.map("TEntry", fieldbackground=[("readonly", "#28171e"), ("disabled", "#21151a")])
    style.configure("TCombobox", fieldbackground="#28171e", background="#321821", foreground=TEXT, arrowcolor=ACCENT, bordercolor="#59303c", padding=7)
    style.map("TCombobox", fieldbackground=[("readonly", "#28171e")], foreground=[("readonly", TEXT)])
    for name in ("TCheckbutton", "TRadiobutton"):
        style.configure(name, background=CARD, foreground=TEXT, indicatorbackground="#503440", indicatorforeground=ACCENT, focuscolor=ACCENT)
        style.map(name, background=[("active", CARD)], indicatorbackground=[("selected", ACCENT)])
    style.configure("Horizontal.TProgressbar", background=ACCENT, troughcolor="#3c2029", borderwidth=0, thickness=5)
    style.configure("Horizontal.TScale", background=CARD, troughcolor="#503440")
    style.configure("TNotebook", background=BG, borderwidth=0, tabmargins=0)
    style.layout("TNotebook.Tab", [])
    style.configure("Vertical.TScrollbar", background="#693241", troughcolor=BG, borderwidth=0, arrowsize=12)
    for name in ('TButton', 'TEntry', 'TCombobox', 'Horizontal.TScale', 'Vertical.TScrollbar'):
        style.configure(name, lightcolor='#59303c', darkcolor='#59303c')
    style.configure('TNotebook', bordercolor=BG, lightcolor=BG, darkcolor=BG)
    style.configure('Horizontal.TProgressbar', lightcolor=BG, darkcolor=BG, bordercolor=BG)
    style.layout('Horizontal.TProgressbar', [('Horizontal.Progressbar.trough', {'sticky': 'nswe', 'children': [('Horizontal.Progressbar.pbar', {'side': 'left', 'sticky': 'ns'})]})])


class ScrollContent(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.pack(fill="both", expand=True)
        self.canvas = tk.Canvas(self, bg=BG, bd=0, highlightthickness=0)
        bar = ttk.Scrollbar(self, command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=bar.set)
        bar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)
        self.body = ttk.Frame(self.canvas, padding=(24, 12, 24, 18))
        self.window = self.canvas.create_window(0, 0, window=self.body, anchor="nw")
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfigure(self.window, width=e.width))
        self.body.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self._animation = None

    def animate_in(self):
        if self._animation:
            self.after_cancel(self._animation)
        self.canvas.coords(self.window, 0, 10)

        def step(offset):
            self.canvas.coords(self.window, 0, offset)
            if offset > 0:
                self._animation = self.after(16, step, max(0, offset - max(1, offset // 3)))
            else:
                self._animation = None

        step(10)

    def wheel(self, event):
        if self.body.winfo_reqheight() > self.canvas.winfo_height():
            self.canvas.yview_scroll(int(-event.delta / 120), "units")


def card(parent, title, subtitle=None):
    box = ttk.Frame(parent, style="Card.TFrame", padding=16)
    ttk.Label(box, text=title, style="CardTitle.TLabel").pack(anchor="w", pady=(0, 10))
    if subtitle:
        ttk.Label(box, text=subtitle, style="CardHint.TLabel", wraplength=500).pack(anchor="w", pady=(0, 12))
    return box


def label(parent, text):
    ttk.Label(parent, text=text, style="Card.TLabel").pack(anchor="w", pady=(8, 5))


def lock_controls(root, busy):
    if busy:
        root.saved_states = []
        def visit(widget):
            for child in widget.winfo_children():
                if isinstance(child, (ttk.Button, ttk.Entry, ttk.Checkbutton, ttk.Radiobutton, ttk.Scale, tk.Listbox)):
                    root.saved_states.append((child, child.cget('state')))
                    child.configure(state='disabled')
                visit(child)
        visit(root)
    else:
        for widget, state in getattr(root, 'saved_states', []):
            widget.configure(state=state)
        root.saved_states = []


def build_ui(app, discord_class, cut_class, formats, fps_values):
    theme(app)
    shell = ttk.Frame(app)
    shell.pack(fill="both", expand=True)
    sidebar = ttk.Frame(shell, style="Side.TFrame", padding=(16, 22, 14, 18), width=205)
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)
    header = ttk.Frame(sidebar, style="Side.TFrame")
    header.pack(fill="x", pady=(0, 30))
    logo = Path(__file__).parent / "assets" / "vs-conversor.png"
    if logo.exists():
        app.brand_icon = tk.PhotoImage(file=str(logo)).subsample(16)
        ttk.Label(header, image=app.brand_icon, style="BrandAccent.TLabel").pack(anchor="w", pady=(0, 8))
    ttk.Label(header, text="VSY", style="Brand.TLabel").pack(anchor="w")
    ttk.Label(header, text="CONVERTER", style="BrandAccent.TLabel").pack(anchor="w")
    app.nav_buttons = []
    ttk.Label(sidebar, text="WORKSPACE", style="Side.TLabel").pack(anchor="w", padx=8, pady=(0, 8))
    navigation = ttk.Frame(sidebar, style="Side.TFrame")
    navigation.pack(fill="x")
    for index, text in enumerate(("Converter", "Discord", "Cuts")):
        button = ttk.Button(navigation, text=text, style="Nav.TButton", command=lambda i=index: app.notebook.select(i))
        button.pack(fill="x", pady=3)
        app.nav_buttons.append(button)
    app.site_credit = ttk.Label(sidebar, text="frstt.dev  ↗", style="BrandAccent.TLabel", cursor="hand2")
    app.site_credit.pack(side="bottom", anchor="w", padx=8)
    app.site_credit.bind("<Button-1>", lambda _event: webbrowser.open("https://frstt.dev"))
    app.notebook = ttk.Notebook(shell)
    app.notebook.pack(side="left", fill="both", expand=True)
    host = ttk.Frame(app.notebook)
    app.notebook.add(host, text="Converter")
    scroll = ScrollContent(host)
    root = scroll.body
    app.converter_content = root
    ttk.Label(root, text="Converter", font=("Segoe UI", 24, "bold")).pack(anchor="w")
    ttk.Label(root, text="Images and videos in one place. Your originals stay untouched.", style="Hint.TLabel").pack(anchor="w", pady=(4, 20))
    columns = ttk.Frame(root)
    columns.pack(fill="both", expand=True)
    columns.columnconfigure(0, weight=3, minsize=370)
    columns.columnconfigure(1, weight=2, minsize=310)
    files = card(columns, "Files", "Select one or more images. Videos can be exported as GIF.")
    files.grid(row=0, column=0, sticky="nsew", padx=(0, 16))
    toolbar = ttk.Frame(files, style="CardBody.TFrame")
    toolbar.pack(fill="x", pady=(0, 10))
    ttk.Button(toolbar, text="+ Add", command=app.add_files).pack(side="left")
    ttk.Button(toolbar, text="Remove", command=app.remove_selected).pack(side="left", padx=6)
    ttk.Button(toolbar, text="Clear", command=app.clear_files).pack(side="left")
    app.file_list = tk.Listbox(files, height=12, selectmode="extended", font=("Segoe UI", 10), bg="#160f13", fg=TEXT, selectbackground="#792638", selectforeground="white", bd=0, highlightthickness=1, highlightbackground="#59303c", activestyle="none")
    app.file_list.pack(fill="both", expand=True)
    app.file_count = ttk.Label(files, text="0 files", style="CardHint.TLabel")
    app.file_count.pack(anchor="w", pady=(12, 0))
    options = card(columns, "Output settings")
    options.grid(row=0, column=1, sticky="nsew")
    label(options, "Format")
    app.format_combo = ttk.Combobox(options, textvariable=app.output_format, values=formats, state="readonly")
    app.format_combo.pack(fill="x")
    app.format_combo.bind("<<ComboboxSelected>>", app._format_changed)
    label(options, "Quality (images)")
    app.quality_label = ttk.Label(options, text="90%", style="CardHint.TLabel")
    app.quality_label.pack(anchor="e")
    ttk.Scale(options, from_=1, to=100, variable=app.quality, command=app._quality_changed).pack(fill="x")
    label(options, "Video GIF frame rate")
    app.fps_combo = ttk.Combobox(options, textvariable=app.gif_fps, values=fps_values, state="readonly")
    app.fps_combo.pack(fill="x")
    app.fps_combo.bind("<<ComboboxSelected>>", lambda e: app._save_gif_fps())
    ttk.Checkbutton(options, text="Resize", variable=app.resize_enabled, command=app._toggle_resize).pack(anchor="w", pady=(18, 6))
    dimensions = ttk.Frame(options, style="CardBody.TFrame")
    dimensions.pack(fill="x")
    app.width_entry = ttk.Entry(dimensions, textvariable=app.width, width=8, state="disabled")
    app.width_entry.pack(side="left")
    ttk.Label(dimensions, text=" × ", style="Card.TLabel").pack(side="left")
    app.height_entry = ttk.Entry(dimensions, textvariable=app.height, width=8, state="disabled")
    app.height_entry.pack(side="left")
    ttk.Label(options, text="Width × height in pixels.\nLeave a field empty to keep the aspect ratio.", style="CardHint.TLabel").pack(anchor="w", pady=8)
    ttk.Checkbutton(options, text="Keep image metadata", variable=app.keep_metadata).pack(anchor="w", pady=6)
    dest = card(root, "Destination", "Remembered automatically for each file type.")
    dest.pack(fill="x", pady=(16, 0))
    app.destination_entry = ttk.Entry(dest, textvariable=app.output_dir)
    app.destination_entry.pack(side="left", fill="x", expand=True)
    app.destination_entry.bind("<FocusOut>", lambda e: app._save_current_destination())
    ttk.Button(dest, text="Choose folder", command=app.choose_output).pack(side="right", padx=(10, 0))
    bottom = ttk.Frame(host, padding=(24, 12, 36, 18))
    scroll.pack_forget()
    bottom.pack(side='bottom', fill='x')
    scroll.pack(fill='both', expand=True)
    app.progress = ttk.Progressbar(bottom, mode="indeterminate")
    app.progress.configure(mode="determinate", value=0)
    app.progress.pack(fill="x", pady=(0, 12))
    ttk.Label(bottom, textvariable=app.status, wraplength=760, style="Hint.TLabel").pack(anchor="w", pady=(0, 10))
    app.convert_button = ttk.Button(bottom, text="Convert files", style="Accent.TButton", command=app.start_conversion)
    app.convert_button.pack(side="left")
    app.cancel_button = ttk.Button(bottom, text="Cancel", state="disabled", command=app.cancel_conversion)
    app.cancel_button.pack(side="left", padx=10)
    app.discord_tab = discord_class(app.notebook, app)
    app.notebook.add(app.discord_tab, text="Discord")
    app.cut_tab = cut_class(app.notebook, app)
    app.notebook.add(app.cut_tab, text="Cuts")
    def nav(event=None):
        selected = app.notebook.index(app.notebook.select())
        for i, button in enumerate(app.nav_buttons):
            button.configure(style="ActiveNav.TButton" if i == selected else "Nav.TButton")
        if event and not getattr(app, "lightweight_ui", False):
            (scroll, app.discord_tab.scroll, app.cut_tab.scroll)[selected].animate_in()
    app.notebook.bind("<<NotebookTabChanged>>", nav)
    def wheel(event):
        if event.widget.winfo_class() not in {"Listbox", "TCombobox"}:
            scrolls = (scroll, app.discord_tab.scroll, app.cut_tab.scroll)
            scrolls[app.notebook.index(app.notebook.select())].wheel(event)
    app.bind("<MouseWheel>", wheel)
    nav()
