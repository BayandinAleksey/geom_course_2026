from pathlib import Path
import pandas as pd
import numpy as np
def path():
    ROOT = Path(__file__).resolve().parents[2]
    path_layers = ROOT / "data" / "raw" / "hw01" / "layers.xlsx"
    path_pumping = ROOT / "data" / "raw" / "hw01" / "pumping_test.txt"
    path_wells = ROOT / "data" / "raw" / "hw01" / "wells.csv"
    return path_layers, path_pumping, path_wells, ROOT
def read_wells(path_wells):
    df_wells = pd.read_csv(path_wells)
    return df_wells
def read_layers(path_layers):
    df_layers = pd.read_excel(path_layers)
    return df_layers
def read_pumping_test(path_pumping):
    df_pumping = pd.read_csv(path_pumping, sep="\t")
    return df_pumping
def proverka(table):
    print(table.shape)       # число строк и столбцов
    print(table.columns)     # названия столбцов
    print(table.dtypes)      # тип данных каждого столбца
    print(table.head(5))      # первые пять строк
def minmaxmean(array, string):
    min_val = array[string].min()
    max_val = array[string].max()
    mean_val = array[string].mean()
    print(min_val, max_val, mean_val)
class DatasetInfo:
    def __init__(self, name, table):
        self.name = name
        self.rows, self.columns = table.shape

    def describe(self):
        return f"{self.name}: {self.rows} строк, {self.columns} столбцов"