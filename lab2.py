import matplotlib.pyplot as plt
import numpy as np


def M(U, A, B, C):
    a_delta_b = A ^ B
    not_a_delta_b = U - a_delta_b
    not_c = U - C
    print(f"A Δ B          = {sorted(list(a_delta_b))}")
    print(f"not(A Δ B)     = {sorted(list(not_a_delta_b))}")
    print(f"not(C)         = {sorted(list(not_c))}\n")
    return not_a_delta_b & not_c

def Print(U, A, B, C):
    print(f"U = {sorted(list(U))}")
    print(f"A = {sorted(list(A))}")
    print(f"B = {sorted(list(B))}")
    print(f"C = {sorted(list(C))}\n")
    print("not(A Δ B) ∩ not(C):\n")
    result = M(U, A, B, C)
    print(f"Відповідь: {sorted(list(result))}\n")
    return result

def plot_venn():

    left, right = -1.18, 1.18
    bottom, top = -1.05, 0.83

    xs = np.linspace(left, right, 700)
    ys = np.linspace(bottom, top, 700)
    X, Y = np.meshgrid(xs, ys)

    radius = 0.66
    centers = {"A": (-0.40, 0.12), "B": (0.40, 0.12), "C": (0.0, -0.36)}
    a = (X - centers["A"][0]) ** 2 + (Y - centers["A"][1]) ** 2 <= radius ** 2
    b = (X - centers["B"][0]) ** 2 + (Y - centers["B"][1]) ** 2 <= radius ** 2
    c = (X - centers["C"][0]) ** 2 + (Y - centers["C"][1]) ** 2 <= radius ** 2

    mask = ~(a ^ b) & ~c

    fig, ax = plt.subplots(figsize=(6, 4.8))
    ax.set_xlim(left - 0.08, right + 0.08)
    ax.set_ylim(bottom - 0.05, top + 0.10)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(
        plt.Rectangle(
            (left, bottom), right - left, top - bottom,
            fill=False, lw=1.0, edgecolor="black", zorder=2,
        )
    )

    rgba = np.zeros(mask.shape + (4,))
    rgba[..., :3] = 0.45
    rgba[..., 3] = np.where(mask, 0.50, 0.0)
    ax.imshow(
        rgba,
        extent=(left, right, bottom, top),
        origin="lower",
        zorder=1,
    )

    for cx, cy in centers.values():
        ax.add_patch(
            plt.Circle((cx, cy), radius, fill=False,
                       lw=1.0, edgecolor="black", zorder=3)
        )

    ax.text(1.06, 0.74, "U", fontsize=10, ha="center", va="center")
    ax.text(-0.95, 0.63, "A", fontsize=10, ha="center", va="center")
    ax.text(0.95, 0.63, "B", fontsize=10, ha="center", va="center")
    ax.text(0.62, -0.78, "C", fontsize=10, ha="center", va="center")

    ax.text(
        0.5, -0.04,
        r"$\neg\,(A \,\Delta\, B)\ \cap\ \neg\,C$",
        transform=ax.transAxes, ha="center", va="top", fontsize=14,
    )

    fig.tight_layout()
    return fig





DATASETS = [
    (
        {1, 2, 3, 4, 5, 6, 7, 8, 9, 10},
        {1, 2, 3, 4},
        {3, 4, 5, 6},
        {2, 6, 7},
    ),
    (
        {'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'},
        {'a', 'b', 'c'},
        {'b', 'c', 'd'},
        {'d', 'e'},
    ),
]


def main():
    for U, A, B, C in DATASETS:
        if A.issubset(U) and B.issubset(U) and C.issubset(U):
            Print(U, A, B, C)

    plot_venn()
    plt.show()


if __name__ == "__main__":
    main()
