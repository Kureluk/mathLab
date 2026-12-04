import math
import tkinter as tk
from tkinter import messagebox, ttk

from lab4_logic import format_number
from lab5_logic import COLORS


def build_ui(root):
    """Створює головне вікно та повертає словник з елементами інтерфейсу."""
    root.title("Лабораторні роботи 4–5: Теорія графів і дерева")

    win_w = 800
    win_h = 540

    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()

    x = int((screen_w - win_w) * 0.80)
    y = (screen_h - win_h) // 2

    root.geometry(f"{win_w}x{win_h}+{x}+{y}")

    # 1. Верхній контейнер для двох графів
    graphs_container = tk.Frame(root)
    graphs_container.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=7, pady=(7, 0))

    # 2. Нижня панель налаштувань
    options_frame = tk.LabelFrame(root, text="Options", bd=2, relief="solid", bg="#f0f0f0")
    options_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=7, pady=7)

    # 3. Два графи зверху
    first_graph = tk.LabelFrame(graphs_container, text="G1", bd=2, relief="solid", bg="#f0f0f0")
    second_graph = tk.LabelFrame(graphs_container, text="G2", bd=2, relief="solid", bg="#f0f0f0")

    first_graph.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 3))
    second_graph.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(3, 0))

    first_canvas = tk.Canvas(first_graph, bg="white", highlightthickness=0)
    first_canvas.pack(fill=tk.BOTH, expand=True)

    second_canvas = tk.Canvas(second_graph, bg="white", highlightthickness=0)
    second_canvas.pack(fill=tk.BOTH, expand=True)

    # --- Елементи всередині options_frame ---

    # Рядок 0: вибір графа, вершини, тип матриці
    row0 = tk.Frame(options_frame, bg="#f0f0f0")
    row0.grid(row=0, column=0, sticky="w", padx=10, pady=(6, 2))

    graph_var = tk.StringVar(value="G1")

    tk.Label(row0, text="Граф:", bg="#f0f0f0").pack(side="left")
    tk.Radiobutton(row0, text="G1", variable=graph_var, value="G1", bg="#f0f0f0").pack(side="left")
    tk.Radiobutton(row0, text="G2", variable=graph_var, value="G2", bg="#f0f0f0").pack(side="left")

    tk.Label(row0, text="Вершини (n):", bg="#f0f0f0").pack(side="left", padx=(20, 5))
    entry_n = tk.Entry(row0, width=6, justify="center")
    entry_n.insert(0, "5")
    entry_n.pack(side="left")

    tk.Label(row0, text="Матриця:", bg="#f0f0f0").pack(side="left", padx=(20, 5))
    combo = ttk.Combobox(
        row0,
        values=["суміжності", "інцидентності"],
        state="readonly",
        width=14,
    )
    combo.current(0)
    combo.pack(side="left")

    def clear_combo_selection(event):
        """Прибирає виділення в полі вибору після вибору значення."""
        combo.selection_clear()
        root.focus()

    combo.bind("<<ComboboxSelected>>", clear_combo_selection)

    # Рядок 1: ребра і створення графа
    row1 = tk.Frame(options_frame, bg="#f0f0f0")
    row1.grid(row=1, column=0, sticky="w", padx=10, pady=2)

    tk.Label(row1, text="Ребра (m):", bg="#f0f0f0").pack(side="left")
    entry_m = tk.Entry(row1, width=6, justify="center")
    entry_m.insert(0, "4")
    entry_m.pack(side="left", padx=(5, 20))

    create_grid_button = tk.Button(row1, text="Створити сітку")
    create_grid_button.pack(side="left", padx=5)

    create_graph_button = tk.Button(row1, text="Створити граф")
    create_graph_button.pack(side="left", padx=5)

    # Рядок 2: операції
    row2 = tk.Frame(options_frame, bg="#f0f0f0")
    row2.grid(row=2, column=0, sticky="w", padx=10, pady=2)

    tk.Label(row2, text="Операції:", bg="#f0f0f0").pack(side="left")

    union_button = tk.Button(row2, text="Об'єднання")
    union_button.pack(side="left", padx=(5, 2))

    intersection_button = tk.Button(row2, text="Перетин")
    intersection_button.pack(side="left", padx=2)

    difference_button = tk.Button(row2, text="Різниця")
    difference_button.pack(side="left", padx=2)

    complement_button = tk.Button(row2, text="Доповнення")
    complement_button.pack(side="left", padx=2)

    # Рядок 3: алгоритми
    row3 = tk.Frame(options_frame, bg="#f0f0f0")
    row3.grid(row=3, column=0, sticky="w", padx=10, pady=(2, 6))

    tk.Label(row3, text="Алгоритми:", bg="#f0f0f0").pack(side="left")

    isomorphism_button = tk.Button(row3, text="Ізоморфізм")
    isomorphism_button.pack(side="left", padx=(5, 2))

    fleury_button = tk.Button(row3, text="Фльорі")
    fleury_button.pack(side="left", padx=2)

    tk.Label(row3, text="Дейкстра: від", bg="#f0f0f0").pack(side="left", padx=(15, 3))

    start_entry = tk.Entry(row3, width=4, justify="center")
    start_entry.insert(0, "1")
    start_entry.pack(side="left")

    tk.Label(row3, text="до", bg="#f0f0f0").pack(side="left", padx=3)

    end_entry = tk.Entry(row3, width=4, justify="center")
    end_entry.insert(0, "2")
    end_entry.pack(side="left")

    dijkstra_button = tk.Button(row3, text="Знайти")
    dijkstra_button.pack(side="left", padx=(5, 0))

    # Рядок 4: розфарбування графа у три кольори (лабораторна робота 5)
    row4 = tk.Frame(options_frame, bg="#f0f0f0")
    row4.grid(row=4, column=0, sticky="w", padx=10, pady=(2, 8))

    tk.Label(row4, text="Дерева (лаб. 5):", bg="#f0f0f0").pack(side="left")

    color_button = tk.Button(row4, text="Розфарбувати у 3 кольори")
    color_button.pack(side="left", padx=(5, 2))

    tree_button = tk.Button(row4, text="Дерево пошуку")
    tree_button.pack(side="left", padx=2)

    petersen_button = tk.Button(row4, text="Приклад: Петерсен")
    petersen_button.pack(side="left", padx=(12, 0))

    return {
        "graphs_container": graphs_container,
        "options_frame": options_frame,
        "first_graph": first_graph,
        "second_graph": second_graph,
        "first_canvas": first_canvas,
        "second_canvas": second_canvas,
        "graph_var": graph_var,
        "entry_n": entry_n,
        "entry_m": entry_m,
        "combo": combo,
        "create_grid_button": create_grid_button,
        "create_graph_button": create_graph_button,
        "union_button": union_button,
        "intersection_button": intersection_button,
        "difference_button": difference_button,
        "complement_button": complement_button,
        "isomorphism_button": isomorphism_button,
        "fleury_button": fleury_button,
        "start_entry": start_entry,
        "end_entry": end_entry,
        "dijkstra_button": dijkstra_button,
        "color_button": color_button,
        "tree_button": tree_button,
        "petersen_button": petersen_button,
    }


def draw_graph(canvas, graph, path=None, color_ids=None):
    """Малює граф на полотні; заданий шлях підсвічується червоним.

    Якщо передано color_ids (список індексів кольорів), вершини
    зафарбовуються відповідними кольорами.
    """
    canvas.delete("all")

    width = canvas.winfo_width()
    height = canvas.winfo_height()

    if width < 20 or height < 20:
        return

    if graph is None:
        canvas.create_text(width / 2, height / 2, text="Граф не задано", fill="gray")
        return

    if graph.n == 0:
        canvas.create_text(width / 2, height / 2, text="Порожній граф", fill="gray")
        return

    center_x = width / 2
    center_y = height / 2
    radius = min(width, height) / 2 - 30

    positions = []
    for i in range(graph.n):
        angle = 2 * math.pi * i / graph.n - math.pi / 2
        x = center_x + radius * math.cos(angle)
        y = center_y + radius * math.sin(angle)
        positions.append((x, y))

    if graph.n == 1:
        positions[0] = (center_x, center_y)

    for u, v, weight in graph.edges():
        x1, y1 = positions[u]
        x2, y2 = positions[v]

        color = "black"
        if path is not None and is_path_edge(path, u, v):
            color = "red"

        canvas.create_line(x1, y1, x2, y2, fill=color, width=2)

        if weight != 1:
            dx = x2 - x1
            dy = y2 - y1
            length = math.hypot(dx, dy)
            if length == 0:
                length = 1
            mx = (x1 + x2) / 2 - dy / length * 10
            my = (y1 + y2) / 2 + dx / length * 10
            canvas.create_text(mx, my, text=format_number(weight), fill="blue")

    for i, (x, y) in enumerate(positions):
        colored = (
            color_ids is not None
            and i < len(color_ids)
            and color_ids[i] is not None
        )

        if colored:
            color = COLORS[color_ids[i] % len(COLORS)]
            text_fill = "white"
        else:
            color = "lightblue"
            text_fill = "black"

        outline = "black"
        outline_width = 1

        if path is not None and i in path:
            if not colored:
                color = "red"
                text_fill = "white"
            outline = "red"
            outline_width = 3

        canvas.create_oval(
            x - 15,
            y - 15,
            x + 15,
            y + 15,
            fill=color,
            outline=outline,
            width=outline_width,
        )
        canvas.create_text(x, y, text=str(i + 1), fill=text_fill)

    if color_ids is not None:
        draw_color_legend(canvas)


def draw_color_legend(canvas):
    """Малює в лівому верхньому куті позначення трьох кольорів."""
    legend_width = 3 * 38 + 10

    canvas.create_rectangle(
        8,
        8,
        8 + legend_width,
        36,
        fill="white",
        outline="#b0b0b0",
    )

    for index, color in enumerate(COLORS):
        cx = 8 + 24 + index * 38
        cy = 22
        canvas.create_oval(
            cx - 9,
            cy - 9,
            cx + 9,
            cy + 9,
            fill=color,
            outline="black",
        )
        canvas.create_text(
            cx,
            cy,
            text=str(index + 1),
            fill="white",
            font=("TkDefaultFont", 8, "bold"),
        )


def is_path_edge(path, u, v):
    """Перевіряє, чи є ребро (u, v) частиною шляху."""
    for i in range(len(path) - 1):
        if (path[i] == u and path[i + 1] == v) or (path[i] == v and path[i + 1] == u):
            return True
    return False


class MatrixWindow:
    """Вікно для введення матриці суміжності або інцидентності."""

    def __init__(self, root, title, kind, rows, cols, on_build):
        """Створює вікно з полями матриці та кнопками."""
        self.kind = kind
        self.on_build = on_build
        self.updating = False

        self.window = tk.Toplevel(root)
        self.window.title(title)
        self.window.resizable(False, False)

        tk.Label(
            self.window,
            text="0 — немає ребра, додатне число — вага. Заповніть матрицю і натисніть «Побудувати граф».",
            wraplength=320,
            justify="left",
        ).pack(pady=(8, 0), padx=8)

        grid = tk.Frame(self.window, padx=8, pady=8)
        grid.pack()

        tk.Label(grid, text="").grid(row=0, column=0)

        for col in range(cols):
            if kind == "суміжності":
                text = str(col + 1)
            else:
                text = f"e{col + 1}"
            tk.Label(grid, text=text).grid(row=0, column=col + 1, padx=2, pady=2)

        self.vars = []

        for row in range(rows):
            tk.Label(grid, text=str(row + 1)).grid(row=row + 1, column=0, padx=2, pady=2)

            row_vars = []
            for col in range(cols):
                var = tk.StringVar(value="0")
                entry = tk.Entry(grid, textvariable=var, width=4, justify="center")
                entry.grid(row=row + 1, column=col + 1, padx=1, pady=1)

                if kind == "суміжності":
                    if row == col:
                        entry.config(state="disabled")
                    else:
                        var.trace_add("write", lambda *args, r=row, c=col: self.mirror(r, c))

                row_vars.append(var)

            self.vars.append(row_vars)

        buttons = tk.Frame(self.window)
        buttons.pack(pady=(0, 8))

        tk.Button(buttons, text="Побудувати граф", command=self.build).pack(side="left", padx=5)
        tk.Button(buttons, text="Закрити", command=self.close).pack(side="left", padx=5)

    def mirror(self, row, col):
        """Дублює значення у симетричну клітинку матриці суміжності."""
        if self.updating:
            return

        self.updating = True
        self.vars[col][row].set(self.vars[row][col].get())
        self.updating = False

    def get_matrix(self):
        """Зчитує матрицю з полів і перевіряє, що всі значення — числа."""
        matrix = []

        for row_index, row_vars in enumerate(self.vars):
            row = []
            for col_index, var in enumerate(row_vars):
                text = var.get().strip().replace(",", ".")
                if text == "":
                    row.append(0.0)
                    continue
                try:
                    row.append(float(text))
                except ValueError:
                    raise ValueError(
                        f"Клітинка ({row_index + 1}, {col_index + 1}) містить не число"
                    )
            matrix.append(row)

        return matrix

    def build(self):
        """Будує граф за введеною матрицею або показує помилку."""
        try:
            matrix = self.get_matrix()
            self.on_build(matrix)
        except ValueError as error:
            messagebox.showerror("Помилка", str(error), parent=self.window)
            return

        self.close()

    def close(self):
        """Закриває вікно, якщо воно ще існує."""
        if self.window.winfo_exists():
            self.window.destroy()


def show_graph_window(root, graph, title):
    """Відкриває окреме вікно з намальованим графом."""
    window = tk.Toplevel(root)
    window.title(title)
    window.geometry("420x420")

    canvas = tk.Canvas(window, bg="white", highlightthickness=0)
    canvas.pack(fill=tk.BOTH, expand=True)

    canvas.bind("<Configure>", lambda event: draw_graph(canvas, graph))
    window.after(50, lambda: draw_graph(canvas, graph))
