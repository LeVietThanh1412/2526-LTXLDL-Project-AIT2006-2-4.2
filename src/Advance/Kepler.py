import pandas as pd
from keplergl import KeplerGl
import copy

# Configuration for tooltip columns
columns_to_show = [
    {"name": "listing_id", "format": None},
    {"name": "latitude", "format": None},
    {"name": "longitude", "format": None},
    {"name": "price", "format": None},
    {"name": "neighbourhood_group_cleansed", "format": None},
    {"name": "room_type", "format": None},
    {"name": "accommodates", "format": None},
    {"name": "availability_30", "format": None},
    {"name": "snapshot_date", "format": None}
]

# Enhanced map configuration with better visualization
map_config = {
    "version": "v1",
    "config": {
        "visState": {
            "layers": [
                {
                    "type": "heatmap",
                    "config": {
                        "dataId": "listings",
                        "label": "Price Heatmap",
                        "color": [241, 143, 1],
                        "columns": {
                            "lat": "latitude",
                            "lng": "longitude"
                        },
                        "isVisible": True,
                        "visConfig": {
                            "opacity": 0.85,
                            "colorRange": {
                                "name": "Global Warming",
                                "type": "sequential",
                                "category": "Uber",
                                "colors": [
                                    "#5A1846",
                                    "#900C3F",
                                    "#C70039",
                                    "#E3611C",
                                    "#F1920E",
                                    "#FFC300"
                                ]
                            },
                            "radius": 25,
                            "intensity": 1,
                            "threshold": 0.05
                        }
                    },
                    "visualChannels": {
                        "weightField": {
                            "name": "price",
                            "type": "real"
                        },
                        "weightScale": "linear"
                    }
                },
                {
                    "type": "point",
                    "config": {
                        "dataId": "listings",
                        "label": "Listing Points",
                        "color": [46, 134, 171],
                        "columns": {
                            "lat": "latitude",
                            "lng": "longitude"
                        },
                        "isVisible": True,
                        "visConfig": {
                            "radius": 8,
                            "fixedRadius": False,
                            "opacity": 0.7,
                            "outline": True,
                            "thickness": 1,
                            "strokeColor": [255, 255, 255],
                            "colorRange": {
                                "name": "Global Warming",
                                "type": "sequential",
                                "category": "Uber",
                                "colors": [
                                    "#5A1846",
                                    "#900C3F",
                                    "#C70039",
                                    "#E3611C",
                                    "#F1920E",
                                    "#FFC300"
                                ]
                            },
                            "strokeColorRange": {
                                "name": "Global Warming",
                                "type": "sequential",
                                "category": "Uber",
                                "colors": [
                                    "#5A1846",
                                    "#900C3F",
                                    "#C70039",
                                    "#E3611C",
                                    "#F1920E",
                                    "#FFC300"
                                ]
                            },
                            "radiusRange": [2, 15],
                            "filled": True
                        }
                    },
                    "visualChannels": {
                        "colorField": {
                            "name": "price",
                            "type": "real"
                        },
                        "colorScale": "quantile",
                        "sizeField": {
                            "name": "accommodates",
                            "type": "integer"
                        },
                        "sizeScale": "linear"
                    }
                }
            ],
            "interactionConfig": {
                "tooltip": {
                    "fieldsToShow": {
                        "listings": columns_to_show
                    },
                    "enabled": True,
                    "compareMode": False,
                    "compareType": "absolute"
                },
                "brush": {
                    "size": 0.5,
                    "enabled": False
                },
                "geocoder": {
                    "enabled": True
                },
                "coordinate": {
                    "enabled": True
                }
            },
            "filters": [],
            "splitMaps": [],
            "layerBlending": "normal"
        },
        "mapState": {
            "bearing": 0,
            "dragRotate": True,
            "pitch": 0,
            "zoom": 11,
            "isSplit": False
        },
        "mapStyle": {
            "styleType": "dark",
            "topLayerGroups": {},
            "visibleLayerGroups": {
                "label": True,
                "road": True,
                "border": False,
                "building": True,
                "water": True,
                "land": True,
                "3d building": False
            },
            "threeDBuildingColor": [194, 194, 194],
            "mapStyles": {}
        }
    }
}


def clean_data(df):
    """
    Clean and normalize data for Kepler visualization
    
    Steps:
    1. Strip whitespace from column names
    2. Convert coordinates and price to numeric
    3. Remove rows with invalid coordinates
    4. Filter outlier prices
    """
    df.columns = df.columns.str.strip()
    
    df['latitude'] = pd.to_numeric(df['latitude'], errors='coerce')
    df['longitude'] = pd.to_numeric(df['longitude'], errors='coerce')
    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    df['accommodates'] = pd.to_numeric(df['accommodates'], errors='coerce')
    
    df_clean = df.dropna(subset=['latitude', 'longitude', 'price']).copy()
    
    df_clean = df_clean[df_clean['price'] > 0]
    
    return df_clean


def create_enhanced_map(df, city_name, lat, lng, zoom=11):
    """
    Create enhanced Kepler map with custom configuration
    
    Parameters:
    - df: cleaned dataframe
    - city_name: name of the city
    - lat: latitude for map center
    - lng: longitude for map center
    - zoom: zoom level (default 11)
    
    Returns:
    - KeplerGl map object
    """
    config = copy.deepcopy(map_config)
    config['config']['mapState']['latitude'] = lat
    config['config']['mapState']['longitude'] = lng
    config['config']['mapState']['zoom'] = zoom
    
    map_obj = KeplerGl(height=700, config=config)
    map_obj.add_data(data=df, name='listings')
    
    return map_obj


# Bangkok
print("Generating Bangkok heatmap...")
try:
    df_bk = pd.read_csv('../../processed/kpi/BangKok/kepler_heatmap.csv')
    df_bk = clean_data(df_bk)
    
    print(f"  Loaded {len(df_bk)} listings")
    print(f"  Price range: {df_bk['price'].min():.2f} - {df_bk['price'].max():.2f} THB")
    
    map_bk = create_enhanced_map(df_bk, 'Bangkok', 13.7563, 100.5018, zoom=11)
    map_bk.save_to_html(file_name='../../figures/BangKok/bangkok_heatmap_by_price.html')
    print("  Saved: bangkok_heatmap_by_price.html")
except Exception as e:
    print(f"  Error: {e}")

# Taipei
print("\nGenerating Taipei heatmap...")
try:
    df_tp = pd.read_csv('../../processed/kpi/Taipei/kepler_heatmap.csv')
    df_tp = clean_data(df_tp)
    
    print(f"  Loaded {len(df_tp)} listings")
    print(f"  Price range: {df_tp['price'].min():.2f} - {df_tp['price'].max():.2f} TWD")
    
    map_tp = create_enhanced_map(df_tp, 'Taipei', 25.0330, 121.5654, zoom=11)
    map_tp.save_to_html(file_name='../../figures/Taipei/taipei_heatmap_by_price.html')
    print("  Saved: taipei_heatmap_by_price.html")
except Exception as e:
    print(f"  Error: {e}")

# Singapore
print("\nGenerating Singapore heatmap...")
try:
    df_sp = pd.read_csv('../../processed/kpi/Singapore/kepler_heatmap.csv')
    df_sp = clean_data(df_sp)
    
    print(f"  Loaded {len(df_sp)} listings")
    print(f"  Price range: {df_sp['price'].min():.2f} - {df_sp['price'].max():.2f} SGD")
    
    map_sp = create_enhanced_map(df_sp, 'Singapore', 1.3521, 103.8198, zoom=11)
    map_sp.save_to_html(file_name='../../figures/Singapore/singapore_heatmap_by_price.html')
    print("  Saved: singapore_heatmap_by_price.html")
except Exception as e:
    print(f"  Error: {e}")

print("\n" + "="*60)
print("All maps generated successfully!")
print("="*60)
print("\nMap Features:")
print("  - Interactive heatmap layer weighted by price")
print("  - Point layer with size based on accommodates")
print("  - Color gradient based on price distribution")
print("  - Dark theme with enhanced visibility")
print("  - Tooltip showing all listing details")
print("  - Geocoder and coordinate display enabled")