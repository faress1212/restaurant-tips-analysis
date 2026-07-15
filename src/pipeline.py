"""
Pipeline function for the Restaurant Tips Analysis project. Since this
project is primarily exploratory (no ML model to train), the "pipeline"
loads the data and builds the bonus Folium map, ready for use by the
notebook or main.py.
"""

import os

from src.data.load_data import load_data
from src.utils.config import load_config
from src.visualization.maps import build_egypt_cities_map


def run_pipeline(config: dict = None) -> dict:
    """
    Run the Restaurant Tips Analysis pipeline: load the tips dataset and
    build the bonus Folium map.

    Args:
        config (dict, optional): Parsed config. Loads config/config.yaml
                                  if not provided.

    Returns:
        dict: {"df": tips dataframe, "map_path": path to saved HTML map}
    """
    config = config or load_config()

    df = load_data()

    map_output_path = config["output"]["map_output_path"]
    os.makedirs(os.path.dirname(map_output_path), exist_ok=True)
    build_egypt_cities_map(output_path=map_output_path)

    return {"df": df, "map_path": map_output_path}
