import tkinter as tk
from tkinter import messagebox

from lab4_logic import (
    Graph,
    complement,
    difference,
    fleury,
    format_number,
    graph_from_adjacency,
    graph_from_incidence,
    intersection,
    is_isomorphic,
    shortest_path,
    union,
)
from lab4_view import MatrixWindow, build_ui, draw_graph, show_graph_window
from lab5_logic import COLOR_NAMES, PETERSEN_EDGES, color_graph
from lab5_view import show_search_tree_window


root = None
ui = None

graphs = {"G1": None, "G2": None}
paths = {"G1": None, "G2": None}
colorings = {"G1": None, "G2": None}
color_results = {"G1": None, "G2": None}

matrix_window = None
matrix_graph = None


def selected_name():
    """Повертає назву вибраного графа (G1 або G2)."""
    return ui["graph_var"].get()


def redraw(name):
    """Перемальовує вибраний граф на його полотні."""
    if name == "G1":
        canvas = ui["first_canvas"]
    else:
        canvas = ui["second_canvas"]

    draw_graph(canvas, graphs[name], paths[name], colorings[name])


def get_graph(name):
    """Повертає граф за назвою; якщо його немає — помилка."""
    if graphs[name] is None:
        raise ValueError(f"Спочатку створіть граф {name}")
    return graphs[name]


def create_grid():
    """Відкриває вікно для введення матриці вибраного графа."""
    global matrix_window, matrix_graph

    name = selected_name()
    kind = ui["combo"].get()

    try:
        n = int(ui["entry_n"].get())
    except ValueError:
        messagebox.showerror("Помилка", "Кількість вершин має бути цілим числом")
        return

    if n < 1 or n > 10:
        messagebox.showerror("Помилка", "Кількість вершин має бути від 1 до 10")
        return

    if kind == "суміжності":
        rows = n
        cols = n
    else:
        try:
            m = int(ui["entry_m"].get())
        except ValueError:
            messagebox.showerror("Помилка", "Кількість ребер має бути цілим числом")
            return

        if m < 1 or m > 20:
            messagebox.showerror("Помилка", "Кількість ребер має бути від 1 до 20")
            return

        rows = n
        cols = m

    if matrix_window is not None and matrix_window.window.winfo_exists():
        matrix_window.close()

    def on_build(matrix):
        """Передає готову матрицю у build_graph."""
        build_graph(name, kind, matrix)

    matrix_window = MatrixWindow(root, f"{name}: матриця {kind}", kind, rows, cols, on_build)
    matrix_graph = name


def build_graph(name, kind, matrix):
    """Будує граф із матриці, зберігає його та перемальовує."""
    if kind == "суміжності":
        graph = graph_from_adjacency(matrix)
    else:
        graph = graph_from_incidence(matrix)

    graphs[name] = graph
    paths[name] = None
    colorings[name] = None
    color_results[name] = None
    redraw(name)

    ui["entry_m"].delete(0, tk.END)
    ui["entry_m"].insert(0, str(len(graph.edges())))


def create_graph():
    """Будує граф за даними вже відкритого вікна матриці."""
    global matrix_window

    if matrix_window is None or not matrix_window.window.winfo_exists():
        messagebox.showinfo("Підказка", "Спочатку створіть сітку")
        return

    try:
        matrix = matrix_window.get_matrix()
        build_graph(matrix_graph, matrix_window.kind, matrix)
    except ValueError as error:
        messagebox.showerror("Помилка", str(error))
        return

    matrix_window.close()
    matrix_window = None


def do_load_petersen():
    """Завантажує граф Петерсена як приклад для розфарбування."""
    name = selected_name()
    graph = Graph(10)
    for u, v in PETERSEN_EDGES:
        graph.add_edge(u, v)

    graphs[name] = graph
    paths[name] = None
    colorings[name] = None
    color_results[name] = None

    ui["entry_n"].delete(0, tk.END)
    ui["entry_n"].insert(0, "10")
    ui["entry_m"].delete(0, tk.END)
    ui["entry_m"].insert(0, str(len(graph.edges())))

    redraw(name)


def do_union():
    """Показує об'єднання G1 і G2 в окремому вікні."""
    try:
        result = union(get_graph("G1"), get_graph("G2"))
    except ValueError as error:
        messagebox.showerror("Помилка", str(error))
        return

    show_graph_window(root, result, "G1 ∪ G2")


def do_intersection():
    """Показує перетин G1 і G2 в окремому вікні."""
    try:
        result = intersection(get_graph("G1"), get_graph("G2"))
    except ValueError as error:
        messagebox.showerror("Помилка", str(error))
        return

    show_graph_window(root, result, "G1 ∩ G2")


def do_difference():
    """Показує різницю вибраного графа та іншого."""
    name = selected_name()
    other = "G2" if name == "G1" else "G1"

    try:
        result = difference(get_graph(name), get_graph(other))
    except ValueError as error:
        messagebox.showerror("Помилка", str(error))
        return

    show_graph_window(root, result, f"{name} \\ {other}")


def do_complement():
    """Показує доповнення вибраного графа."""
    name = selected_name()

    try:
        result = complement(get_graph(name))
    except ValueError as error:
        messagebox.showerror("Помилка", str(error))
        return

    show_graph_window(root, result, f"Доповнення {name}")


def do_isomorphism():
    """Перевіряє ізоморфізм G1 і G2 та показує результат."""
    try:
        g1 = get_graph("G1")
        g2 = get_graph("G2")
    except ValueError as error:
        messagebox.showerror("Помилка", str(error))
        return

    if is_isomorphic(g1, g2):
        messagebox.showinfo("Ізоморфізм", "Графи ізоморфні")
    else:
        messagebox.showinfo("Ізоморфізм", "Графи не ізоморфні")


def do_fleury():
    """Будує шлях Фльорі для вибраного графа та підсвічує його."""
    name = selected_name()

    try:
        path = fleury(get_graph(name))
    except ValueError as error:
        messagebox.showerror("Помилка", str(error))
        return

    paths[name] = path
    redraw(name)

    text = " → ".join(str(v + 1) for v in path)
    messagebox.showinfo("Шлях Фльорі", text)


def do_dijkstra():
    """Знаходить найкоротший шлях для вибраного графа та підсвічує його."""
    name = selected_name()

    try:
        graph = get_graph(name)
    except ValueError as error:
        messagebox.showerror("Помилка", str(error))
        return

    try:
        start = int(ui["start_entry"].get()) - 1
        end = int(ui["end_entry"].get()) - 1
    except ValueError:
        messagebox.showerror("Помилка", "Номери вершин мають бути цілими числами")
        return

    if start < 0 or start >= graph.n or end < 0 or end >= graph.n:
        messagebox.showerror("Помилка", "Неправильний номер вершини")
        return

    try:
        path, distance = shortest_path(graph, start, end)
    except ValueError as error:
        messagebox.showerror("Помилка", str(error))
        return

    paths[name] = path
    redraw(name)

    text = " → ".join(str(v + 1) for v in path)
    messagebox.showinfo("Дейкстра", f"Шлях: {text}\nДовжина: {format_number(distance)}")


def do_color_graph():
    """Розфарбовує вибраний граф у 3 кольори деревом пошуку."""
    name = selected_name()

    try:
        graph = get_graph(name)
    except ValueError as error:
        messagebox.showerror("Помилка", str(error))
        return

    result = color_graph(graph, 3)
    colorings[name] = result.colors
    color_results[name] = result
    paths[name] = None
    redraw(name)

    if result.colors is None:
        messagebox.showwarning(
            "Розфарбування у 3 кольори",
            "Цей граф неможливо розфарбувати у 3 кольори "
            "(хроматичне число більше 3).\n\n"
            "Дерево пошуку з відсіченими гілками буде показано далі.",
        )
    else:
        lines = []
        for index, group in enumerate(result.color_groups):
            vertices = ", ".join(str(vertex + 1) for vertex in group)
            lines.append(
                f"Колір {index + 1} ({COLOR_NAMES[index]}): {vertices or '—'}"
            )

        messagebox.showinfo(
            "Розфарбування у 3 кольори",
            "Розфарбування знайдено:\n\n" + "\n".join(lines),
        )

    show_search_tree_window(root, result, name)


def do_show_tree():
    """Повторно відкриває дерево пошуку для вибраного графа."""
    name = selected_name()
    result = color_results[name]

    if result is None:
        messagebox.showinfo(
            "Дерево пошуку",
            f"Спочатку розфарбуйте граф {name} у 3 кольори.",
        )
        return

    show_search_tree_window(root, result, name)


def main():
    """Запускає графічний інтерфейс лабораторних робіт 4–5."""
    global root, ui

    root = tk.Tk()
    ui = build_ui(root)

    ui["create_grid_button"].config(command=create_grid)
    ui["create_graph_button"].config(command=create_graph)
    ui["union_button"].config(command=do_union)
    ui["intersection_button"].config(command=do_intersection)
    ui["difference_button"].config(command=do_difference)
    ui["complement_button"].config(command=do_complement)
    ui["isomorphism_button"].config(command=do_isomorphism)
    ui["fleury_button"].config(command=do_fleury)
    ui["dijkstra_button"].config(command=do_dijkstra)
    ui["color_button"].config(command=do_color_graph)
    ui["tree_button"].config(command=do_show_tree)
    ui["petersen_button"].config(command=do_load_petersen)

    ui["first_canvas"].bind("<Configure>", lambda event: redraw("G1"))
    ui["second_canvas"].bind("<Configure>", lambda event: redraw("G2"))

    redraw("G1")
    redraw("G2")

    root.mainloop()


if __name__ == "__main__":
    main()
