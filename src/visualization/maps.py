"""
Standalone Folium map demo. Not directly tied to the tips dataset analysis —
included as a bonus demonstration of interactive geographic mapping.
"""

import os

import folium


def build_egypt_cities_map(output_path: str = None):
    """
    Build a Folium map with markers for Cairo and Alexandria, Egypt.

    Args:
        output_path (str, optional): If provided, save the map as an HTML
                                      file to this path.

    Returns:
        folium.Map: The Folium map object. In a Jupyter notebook, simply
                    returning it as the last expression in a cell renders
                    it inline.
    """
    city_map = folium.Map(location=[30.033333, 31.233334], zoom_start=6)

    folium.Marker(location=[30.033333, 31.233334], popup="Cairo").add_to(city_map)
    folium.Marker(location=[31.205753, 29.924526], popup="Alex").add_to(city_map)

    if output_path:
        os.makedirs(os.path.dirname(output_path), exist_ok=True) if os.path.dirname(output_path) else None
        city_map.save(output_path)

    return city_map
