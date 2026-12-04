"""Візуалізація дерева пошуку для лабораторної роботи 5."""

import tkinter as tk

from lab5_logic import COLOR_NAMES, COLORS


# Скільки вузлів дерева показувати одночасно. Сам алгоритм завжди працює
# повністю; обмеження стосується лише малювання дуже великих дерев.
VISIBLE_LIMIT = 350

NODE_RADIUS = 16
X_STEP = 50
Y_STEP = 76
MARGIN = 40


def _visible_nodes(root, solution, limit):
    """Вибирає вузли для показу, залишаючи шлях розв'язку та верхівку дерева."""
    selected = set()

    if solution is not None:
        for node in solution.path_to_root():
            selected.add(node)

    def visit(node):
        if len(selected) >= limit:
            return

        selected.add(node)
        for child in node.children:
            if len(selected) >= limit:
                break
            visit(child)

    visit(root)
    return selected


def _layout(selected, root):
    """Розкладає дерево ярусами: листки по горизонталі, батьки — по центру."""
    positions = {}
    leaf_index = [0]

    def place(node, depth):
        children = [child for child in node.children if child in selected]

        if not children:
            x = leaf_index[0]
            leaf_index[0] += 1
        else:
            for child in children:
                place(child, depth + 1)
            x = (positions[children[0]][0] + positions[children[-1]][0]) / 2

        positions[node] = (x, depth)

    place(root, 0)
    return positions


def _summary(result, graph_name):
    """Формує текст із результатом і статистикою пошуку."""
    if result.colors is None:
        status = "Розфарбувати граф у 3 кольори неможливо."
    else:
        status = "Розфарбування знайдено."

    lines = [
        f"Граф {graph_name}: {result.vertex_count} вершин, {result.edge_count} ребер.",
        status,
    ]

    if result.colors is not None:
        groups = []
        for index, group in enumerate(result.color_groups):
            vertices = ", ".join(str(vertex + 1) for vertex in group)
            groups.append(f"{index + 1} ({COLOR_NAMES[index]}): {vertices or '—'}")
        lines.append("Кольори: " + "; ".join(groups))

    lines.append(
        f"Вузлів дерева: {result.node_count} · "
        f"конфліктів: {result.conflict_count} · "
        f"повернень: {result.backtrack_count}"
    )
    return "\n".join(lines)


def _draw_legend(parent):
    """Малює позначення кольорів і станів вузлів."""
    legend = tk.Frame(parent)
    legend.pack(fill=tk.X, padx=10, pady=(0, 6))

    for index, color in enumerate(COLORS):
        item = tk.Frame(legend)
        item.pack(side=tk.LEFT, padx=(0, 14))

        swatch = tk.Canvas(item, width=18, height=18, highlightthickness=0)
        swatch.pack(side=tk.LEFT)
        swatch.create_oval(1, 1, 17, 17, fill=color, outline="#34495e")

        tk.Label(item, text=f"{index + 1} — {COLOR_NAMES[index]}").pack(
            side=tk.LEFT, padx=(4, 0)
        )

    tk.Label(legend, text="× — конфлікт").pack(side=tk.LEFT, padx=(8, 12))
    tk.Label(legend, text="пунктир — глухий кут").pack(side=tk.LEFT, padx=(0, 12))
    tk.Label(legend, text="жовта рамка — розв'язок").pack(side=tk.LEFT)


def _draw_tree(canvas, selected, positions, solution):
    """Малює вибрані вузли дерева пошуку та ребра між ними."""
    canvas.delete("all")

    if not positions:
        return

    solution_nodes = set(solution.path_to_root()) if solution is not None else set()

    max_x = max(x for x, _ in positions.values())
    max_depth = max(depth for _, depth in positions.values())

    def point(node):
        x, depth = positions[node]
        return MARGIN + x * X_STEP, MARGIN + depth * Y_STEP

    # Спочатку звичайні ребра, потім шлях розв'язку поверх них.
    for node in selected:
        x1, y1 = point(node)
        for child in node.children:
            if child not in selected:
                continue
            x2, y2 = point(child)
            if node in solution_nodes and child in solution_nodes:
                continue
            canvas.create_line(x1, y1, x2, y2, fill="#aab7b8", width=2)

    for node in selected:
        if node not in solution_nodes:
            continue
        x1, y1 = point(node)
        for child in node.children:
            if child in selected and child in solution_nodes:
                x2, y2 = point(child)
                canvas.create_line(x1, y1, x2, y2, fill="#27ae60", width=4)

    for node in selected:
        x, y = point(node)

        if node is solution or node.status == "root":
            fill = "#ecf0f1" if node.status == "root" else COLORS[node.color]
            outline = "#34495e" if node.status == "root" else "#f1c40f"
            width = 2 if node.status == "root" else 4
            dash = None
            text = "∅" if node.status == "root" else str(node.vertex + 1)
            text_fill = "#2c3e50" if node.status == "root" else "white"

        elif node.status == "conflict":
            fill = "#fadbd8"
            outline = "#c0392b"
            width = 2
            dash = None
            text = f"{node.vertex + 1}×"
            text_fill = "#922b21"

        elif node.status == "dead":
            fill = COLORS[node.color]
            outline = "#e67e22"
            width = 2
            dash = (4, 2)
            text = str(node.vertex + 1)
            text_fill = "white"

        else:
            fill = COLORS[node.color]
            outline = "#34495e"
            width = 2
            dash = None
            text = str(node.vertex + 1)
            text_fill = "white"

        canvas.create_oval(
            x - NODE_RADIUS,
            y - NODE_RADIUS,
            x + NODE_RADIUS,
            y + NODE_RADIUS,
            fill=fill,
            outline=outline,
            width=width,
            dash=dash,
        )
        canvas.create_text(
            x,
            y,
            text=text,
            fill=text_fill,
            font=("TkDefaultFont", 8, "bold"),
        )

    width = max_x * X_STEP + 2 * MARGIN
    height = max_depth * Y_STEP + 2 * MARGIN
    canvas.config(scrollregion=(0, 0, width, height))


def show_search_tree_window(root, result, graph_name):
    """Відкриває вікно з деревом пошуку та статистикою розфарбування."""
    if result is None or result.root is None:
        return

    window = tk.Toplevel(root)
    window.title(f"Дерево пошуку — граф {graph_name}")

    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    width = min(960, screen_width - 80)
    height = min(680, screen_height - 120)
    x = (screen_width - width) // 2
    y = (screen_height - height) // 2
    window.geometry(f"{width}x{height}+{x}+{y}")
    window.minsize(620, 420)

    header = tk.Label(
        window,
        text=_summary(result, graph_name),
        justify="left",
        anchor="w",
        font=("TkDefaultFont", 10),
        wraplength=width - 30,
    )
    header.pack(fill=tk.X, padx=10, pady=(10, 6))

    _draw_legend(window)

    hint = tk.Label(
        window,
        text="Число у вузлі — номер вершини, заливка — вибраний колір. "
        "Кожен ярус дерева відповідає наступній вершині.",
        anchor="w",
        fg="#555555",
        wraplength=width - 30,
    )
    hint.pack(fill=tk.X, padx=10, pady=(0, 4))

    selected = _visible_nodes(result.root, result.solution, VISIBLE_LIMIT)
    if len(selected) < result.node_count:
        tk.Label(
            window,
            text=f"Показано {len(selected)} із {result.node_count} вузлів дерева.",
            anchor="w",
            fg="#8e44ad",
        ).pack(fill=tk.X, padx=10, pady=(0, 4))

    canvas_frame = tk.Frame(window)
    canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

    canvas = tk.Canvas(canvas_frame, bg="white", highlightthickness=1)
    horizontal = tk.Scrollbar(canvas_frame, orient=tk.HORIZONTAL, command=canvas.xview)
    vertical = tk.Scrollbar(canvas_frame, orient=tk.VERTICAL, command=canvas.yview)

    canvas.config(xscrollcommand=horizontal.set, yscrollcommand=vertical.set)
    canvas.grid(row=0, column=0, sticky="nsew")
    vertical.grid(row=0, column=1, sticky="ns")
    horizontal.grid(row=1, column=0, sticky="ew")
    canvas_frame.grid_rowconfigure(0, weight=1)
    canvas_frame.grid_columnconfigure(0, weight=1)

    positions = _layout(selected, result.root)
    _draw_tree(canvas, selected, positions, result.solution)

    def on_mousewheel(event):
        """Прокручує дерево колесом миші; Shift — горизонтально."""
        step = int(-event.delta / 120)
        if event.state & 0x0001:
            canvas.xview_scroll(step, "units")
        else:
            canvas.yview_scroll(step, "units")

    window.bind("<MouseWheel>", on_mousewheel)

    return window
