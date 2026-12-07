import matplotlib.pyplot as plt
from pathlib import Path
import pandas as pd

import plot_utils as pu


def main():
    pumping_test_path, wells_clean_path, ROOT = pu.path()
    wells_clean_path = Path("data/processed/hw01/wells_clean.csv")
    figures_dir = ROOT / "figures" / "hw02"

    pumping_test = pd.read_csv(pumping_test_path, sep="\t")
    wells_clean = pd.read_csv(wells_clean_path)

    pu.plot_pressure_over_time(pumping_test, figures_dir)
    pu.plot_pressure_by_radius(wells_clean, figures_dir)

    assert (figures_dir / "pressure_over_time.png").exists()
    assert (figures_dir / "pressure_over_time.svg").exists()
    assert (figures_dir / "pressure_by_radius.png").exists()
    assert (figures_dir / "pressure_by_radius.svg").exists()


if __name__ == "__main__":
    main()
