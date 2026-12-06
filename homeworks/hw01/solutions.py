from pathlib import Path
import data_utils
import pandas as pd
import numpy as np
path_layers, path_pumping, path_wells, ROOT = data_utils.path()
wells_data = data_utils.read_wells(path_wells)
layers_data = data_utils.read_layers(path_layers)
pumping_data = data_utils.read_pumping_test(path_pumping)
data_utils.proverka(wells_data)
data_utils.proverka(layers_data)
data_utils.proverka(pumping_data)
print(wells_data.isna().sum())
wells_clean = wells_data.dropna(subset=["pressure_mpa"]).copy()
print(wells_clean.isna().sum())
assert (wells_clean["radius_m"] > 0).all()
assert (layers_data["thickness_m"] > 0).all()
assert layers_data["porosity_fraction"].between(0, 1).all()
path_output_wells = ROOT / "data" / "processed" / "wells_modified.csv"
wells_clean["pressure_pa"] = wells_clean["pressure_mpa"] * 1000000
wells_clean["pressure_difference_mpa"] = 12 - wells_clean["pressure_mpa"] 
wells_clean["relative_change_percent"] = wells_clean["pressure_difference_mpa"] /12 * 100
wells_clean ["theta_rad"] = wells_clean["azimuth_deg"] * np.pi / 180
wells_clean ["x_check"] = wells_clean["radius_m"] * np.cos(wells_clean["theta_rad"])
wells_clean ["y_check"] = wells_clean["radius_m"] * np.sin(wells_clean["theta_rad"])
print(wells_clean)
print (np.allclose(wells_clean ["x_check"], wells_clean["x_m"], rtol=1e-05, atol=0.02, equal_nan=False))
wells_clean ["log_radius"] = np.log(wells_clean["radius_m"])
pumping_data["decay"] = np.exp( -1 * pumping_data["time_h"] / 36)
print(pumping_data)
table_summary = pd.DataFrame()

table_summary["pressure"] = data_utils.minmaxmean(wells_clean, "pressure_mpa")
table_summary["radius"] = data_utils.minmaxmean(wells_clean, "radius_m")
table_summary["thickness"] = data_utils.minmaxmean(layers_data, "thickness_m")
table_summary["porosity"] = data_utils.minmaxmean(layers_data, "porosity_fraction")

pressure = wells_clean["pressure_mpa"].to_numpy()
print(pressure[0])
print(pressure[-1])    
print(pressure[:3])
print(pressure[2:5]) 
print(pressure[::2])
mask = pressure < pressure.mean()
selected = pressure[mask] 
print(selected)
radius = wells_clean["radius_m"].to_numpy()
mask1 = radius > 100
selected1 = radius[mask1] 
print(selected1)
pressure_matrix = pumping_data[
["boundary_pressure_mpa", "well_pressure_mpa"]
].to_numpy()
print(pressure_matrix.ndim)   # число измерений
print(pressure_matrix.shape)  # размер по каждому измерению
print(pressure_matrix.size)   # общее число элементов
print(pressure_matrix.dtype)  # тип элементов
experiment_1 = pressure_matrix
experiment_2 = pressure_matrix + 0.05

pressure_cube = np.stack([experiment_1, experiment_2], axis=0)
print(pressure_cube[0])
print(pressure_cube[1])
print(pressure_cube[0, 0])
print(pressure_cube[:, :, 1])
pressure_transposed = pressure_matrix.T
flat = pressure_cube.reshape(-1)
restored = flat.reshape(pressure_cube.shape)
assert np.allclose(restored, pressure_cube)
wells_info = data_utils.DatasetInfo("Wells", wells_clean)
pumping_info = data_utils.DatasetInfo("Pumping data", pumping_data)
layers_info = data_utils.DatasetInfo("Layers", layers_data)

print(wells_info.describe())
print(pumping_info.describe())
print(layers_info.describe())
processed_dir = ROOT / "data" / "processed" / "hw01"
exports_dir = ROOT / "exports" / "hw01"

processed_dir.mkdir(parents=True, exist_ok=True)
exports_dir.mkdir(parents=True, exist_ok=True)
wells_clean.to_csv(path_output_wells, index=False)

table_summary.to_excel(processed_dir / "table_summary.xlsx", index=False)
np.save(processed_dir / "pressure_matrix.npy", pressure_matrix)
matrix_loaded = np.load(processed_dir / "pressure_matrix.npy")
np.savez(processed_dir / "pressure_cube.npz", pressure_cube=pressure_cube)
cube_loaded = np.load(processed_dir / "pressure_cube.npz")["pressure_cube"]
stats_pressure = data_utils.minmaxmean(wells_clean, "pressure_mpa")
stats_radius = data_utils.minmaxmean(wells_clean, "radius_m")
stats_thickness = data_utils.minmaxmean(layers_data, "thickness_m")
stats_porosity = data_utils.minmaxmean(layers_data, "porosity_fraction")

# 2. Формируем текст для файла
lines = [
    "Формы массивов:",
    f"pressure_matrix: {pressure_matrix.shape}",
    f"pressure_cube: {pressure_cube.shape}",
    "",
    "Минимум, максимум и среднее:",
    f"pressure_mpa: {stats_pressure}",
    f"radius_m: {stats_radius}",
    f"thickness_m: {stats_thickness}",
    f"porosity_fraction: {stats_porosity}",
]

results_text = "\n".join(lines)
(exports_dir / "results.txt").write_text(results_text, encoding="utf-8")

print(np.allclose(cube_loaded, pressure_cube))
print(np.allclose(matrix_loaded, pressure_matrix))