from pathlib import Path
import matplotlib.pyplot as plt
def path():
    ROOT = Path(__file__).resolve().parents[2]
    path_pumping = ROOT / "data" / "raw" / "hw01" / "pumping_test.txt"
    path_wells = ROOT / "data" / "raw" / "hw01" / "wells.csv"
    return path_pumping, path_wells, ROOT
def plot_pressure_over_time(table, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.plot(
        table["time_h"],
        table["boundary_pressure_mpa"],
        color="tab:blue",
        marker="o",
        label="Давление на границе",
    )
    ax.plot(
        table["time_h"],
        table["well_pressure_mpa"],
        color="tab:orange",
        marker="s",
        label="Давление в скважине",
    )

    ax.set_xlabel("Время, ч")
    ax.set_ylabel("Давление, МПа")
    ax.set_title("Изменение давления во времени")
    ax.legend()
    ax.grid(True, alpha=0.3)

    min_index = table["well_pressure_mpa"].idxmin()
    min_time = table.loc[min_index, "time_h"]
    min_pressure = table.loc[min_index, "well_pressure_mpa"]

    ax.annotate(
        f"{min_pressure:.2f} МПа",
        xy=(min_time, min_pressure),
        xytext=(-55, 18),
        textcoords="offset points",
        arrowprops={"arrowstyle": "->"},
    )

    fig.tight_layout()
    fig.savefig(output_dir / "pressure_over_time.png", dpi=200, bbox_inches="tight")
    fig.savefig(output_dir / "pressure_over_time.svg", bbox_inches="tight")
    plt.close(fig)


def plot_pressure_by_radius(table, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    wells_sorted = table.sort_values("radius_m")
    assert (wells_sorted["radius_m"] > 0).all()

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.plot(
        wells_sorted["radius_m"],
        wells_sorted["pressure_mpa"],
        linestyle="none",
        marker="o",
        markersize=7,
    )

    ax.set_xscale("log")
    ax.set_xlabel("Расстояние, м")
    ax.set_ylabel("Давление, МПа")
    ax.set_title("Давление в наблюдательных скважинах")
    ax.grid(True, alpha=0.3)

    fig.tight_layout()
    fig.savefig(output_dir / "pressure_by_radius.png", dpi=200, bbox_inches="tight")
    fig.savefig(output_dir / "pressure_by_radius.svg", bbox_inches="tight")
    plt.close(fig)