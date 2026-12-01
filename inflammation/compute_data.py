"""Module containing mechanism for calculating standard deviation between datasets.
"""

import glob
import os
import numpy as np

from inflammation import models, views

class CSVDataSource:
    """
    Loads all the inflammation CSV files within a specified directory.
    """

    
    def __init__(self, dir_path):
        self.dir_path = dir_path

    def load_inflammation_data(self):
        data_file_paths = glob.glob(os.path.join(self.dir_path, 'inflammation*.csv'))
        if len(data_file_paths) == 0:
            raise ValueError(f"No inflammation CSV files found in path {self.dir_path}")
        data = map(models.load_csv, data_file_paths) # Load inflammation data from each CSV file
        return list(data) # Return the list of 2D NumPy arrays with inflammation data

class JSONDataSource:
    """
    Loads patient data with inflammation values frm JSON files within a specified folder. 
    """
    def __init__(self, dir_path):
        self.dir_path = dir_path
    def laod_inflammation_data(self):
        data_file_paths = glob.glob(os.path.join(self.dir_path, 'inflammation*.json'))
        if len(data_file_paths) == 0:
            raise ValueError(f"No inflammation JSON files found in path {self.dir_path}")
        data = map(models.laod_json, data_file_paths)
        return list(data)

def analyse_data(data_dir):
    """Calculates the standard deviation by day between datasets.

    Gets all the inflammation data from CSV files within a directory,
    works out the mean inflammation value for each day across all datasets,
    then plots the graphs of standard deviation of these means."""

    data = data_source.load_inflammation_data()

    means_by_day = map(models.daily_mean, data)
    means_by_day_matrix = np.stack(list(means_by_day))

    daily_standard_deviation = np.std(means_by_day_matrix, axis=0)

    graph_data = {
        'standard deviation by day': daily_standard_deviation,
    }
    #views.visualize(graph_data)
    return daily_standard_deviation

_, extension = os.path.splitext(infiles[0])
if extension == '.json':
    data_source = JSONDataSource(os.path.dirname(infiles[0]))
elif extension == '.csv':
    data_source = CSVDataSource(os.path.dirname(infiles[0]))
else:
    raise ValueError(f'Unsupported data file format: {extension}')
analyse_data(data_source)