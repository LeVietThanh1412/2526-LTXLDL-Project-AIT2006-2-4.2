import pandas as pd
from keplergl import KeplerGl
import copy
import os

"""## NÂNG CAO: BẢN ĐỒ PHÂN BỐ (Spatial Visualization)

**MỤC TIÊU:**
- Trực quan hoá phân bố giá theo địa lý
- Dễ dàng nhận diện khu vực cao cấp vs bình dân
- Tạo bản đồ tương tác có thể zoom, pan, xem chi tiết

**CÁCH LÀM:**
1. Load dữ liệu địa lý (GeoJSON) - ranh giới các neighbourhoods
2. Kết hợp với dữ liệu giá từ KPI 13
3. Tạo Choropleth Map (bản đồ tô màu theo giá trị)
4. Thêm tooltips và popups để hiển thị chi tiết
5. Lưu thành HTML file tương tác

**CÔNG CỤ:**
- **Folium**: Thư viện Python tạo bản đồ tương tác
- **GeoJSON**: Định dạng dữ liệu địa lý (polygons)
- **Choropleth**: Kỹ thuật tô màu theo giá trị số liệu

**CÁCH ĐỌC BẢN ĐỒ:**
1. **Màu sắc**: 
   - Vàng nhạt = Giá thấp (rẻ)
   - Cam = Giá trung bình
   - Đỏ đậm = Giá cao (đắt)
2. **Hover chuột**: Xem tên neighbourhood
3. **Click vào khu vực**: Xem giá chính xác (popup)
4. **Legend bên phải**: Thang màu và giá trị tương ứng
5. **Zoom**: Scroll chuột hoặc nút +/- góc trái
6. **Pan**: Kéo thả bản đồ

**ỨNG DỤNG:**
- Du khách: Chọn khu vực gần điểm tham quan với giá phù hợp
- Chủ nhà: So sánh giá với khu vực lân cận
- Phân tích: Phát hiện cluster giá cao/thấp 
"""

print("="*70)
print("KEPLER.GL - INTERACTIVE AIRBNB PRICE VISUALIZATION")
print("="*70)

# Enhanced configuration with better visual design
columns_to_show = [
    {"name": "listing_id", "format": None},
    {"name": "name", "format": None},
    {"name": "neighbourhood", "format": None},
    {"name": "latitude", "format": None},
    {"name": "longitude", "format": None},
    {"name": "price", "format": None},
    {"name": "room_type", "format": None},
    {"name": "accommodates", "format": None},
    {"name": "availability_30", "format": None},
    {"name": "reviews_per_month", "format": None},
    {"name": "snapshot_date", "format": None}
]

# Premium Kepler configuration
map_config = {
    "version": "v1",
    "config": {
        "visState": {
            "layers": [
                # Layer 1: Heatmap weighted by price
                {
                    "type": "heatmap",
                    "config": {
                        "dataId": "listings",
                        "label": "Price Density Heatmap",
                        "color": [255, 203, 0],
                        "columns": {
                            "lat": "latitude",
                            "lng": "longitude"
                        },
                        "isVisible": True,
                        "visConfig": {
                            "opacity": 0.9,
                            "colorRange": {
                                "name": "Custom Heat",
                                "type": "sequential",
                                "category": "Custom",
                                "colors": [
                                    "#FFFFB2",  # Yellow light
                                    "#FECC5C",  # Yellow
                                    "#FD8D3C",  # Orange
                                    "#F03B20",  # Red-Orange
                                    "#BD0026"   # Dark Red
                                ]
                            },
                            "radius": 30,
                            "intensity": 1.2,
                            "threshold": 0.03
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
                # Layer 2: Point layer with detailed info
                {
                    "type": "point",
                    "config": {
                        "dataId": "listings",
                        "label": "Listing Details",
                        "color": [23, 184, 190],
                        "columns": {
                            "lat": "latitude",
                            "lng": "longitude"
                        },
                        "isVisible": True,
                        "visConfig": {
                            "radius": 10,
                            "fixedRadius": False,
                            "opacity": 0.85,
                            "outline": True,
                            "thickness": 2,
                            "strokeColor": [255, 255, 255],
                            "colorRange": {
                                "name": "YlOrRd",
                                "type": "sequential",
                                "category": "ColorBrewer",
                                "colors": [
                                    "#FFFFB2",
                                    "#FECC5C",
                                    "#FD8D3C",
                                    "#F03B20",
                                    "#BD0026"
                                ]
                            },
                            "strokeColorRange": {
                                "name": "Global Warming",
                                "type": "sequential",
                                "category": "Uber",
                                "colors": ["#FFC300", "#FF5733", "#C70039", "#900C3F", "#581845"]
                            },
                            "radiusRange": [3, 20],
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
                        "sizeScale": "sqrt"
                    }
                },
                # Layer 3: Arc layer for high-value listings (optional, can toggle off)
                {
                    "type": "arc",
                    "config": {
                        "dataId": "listings",
                        "label": "Premium Listings Network",
                        "color": [255, 203, 0],
                        "columns": {
                            "lat0": "latitude",
                            "lng0": "longitude",
                            "lat1": "latitude",
                            "lng1": "longitude"
                        },
                        "isVisible": False,  # Hidden by default
                        "visConfig": {
                            "opacity": 0.4,
                            "thickness": 2,
                            "colorRange": {
                                "name": "Global Warming",
                                "type": "sequential",
                                "category": "Uber",
                                "colors": ["#FFC300", "#FF5733", "#C70039"]
                            }
                        }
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
                    "enabled": True
                },
                "geocoder": {
                    "enabled": True
                },
                "coordinate": {
                    "enabled": True
                }
            },
            "filters": [
                {
                    "dataId": ["listings"],
                    "id": "price_filter",
                    "name": ["price"],
                    "type": "range",
                    "enlarged": True,
                    "plotType": "histogram",
                    "animationWindow": "free"
                }
            ],
            "splitMaps": [],
            "layerBlending": "additive"  # Better blending for heatmap + points
        },
        "mapState": {
            "bearing": 0,
            "dragRotate": True,
            "pitch": 30,  # Slight 3D tilt
            "zoom": 11,
            "isSplit": False
        },
        "mapStyle": {
            "styleType": "dark",
            "topLayerGroups": {},
            "visibleLayerGroups": {
                "label": True,
                "road": True,
                "border": True,
                "building": True,
                "water": True,
                "land": True,
                "3d building": True
            },
            "threeDBuildingColor": [32, 32, 32],
            "mapStyles": {}
        }
    }
}


def clean_data(df, city_name):
    """
    Clean and normalize data for Kepler visualization
    
    Steps:
    1. Strip whitespace from column names
    2. Convert coordinates, price, and other numeric fields
    3. Remove rows with invalid coordinates
    4. Add city name column
    5. Handle missing values
    """
    print(f"\n{'='*70}")
    print(f"DATA CLEANING: {city_name}")
    print("="*70)
    
    # Strip column names
    df.columns = df.columns.str.strip()
    
    # Convert numeric columns
    numeric_cols = ['latitude', 'longitude', 'price', 'accommodates', 
                   'availability_30', 'reviews_per_month']
    
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
    
    # Remove invalid coordinates
    initial_count = len(df)
    df_clean = df.dropna(subset=['latitude', 'longitude', 'price']).copy()
    df_clean = df_clean[df_clean['price'] > 0].copy()
    
    removed = initial_count - len(df_clean)
    print(f"  Initial rows: {initial_count:,}")
    print(f"  Removed (invalid coords/price): {removed:,}")
    print(f"  Final rows: {len(df_clean):,}")
    
    # Statistical summary
    print(f"\n  PRICE STATISTICS ({city_name}):")
    print(f"    Min:    {df_clean['price'].min():.2f}")
    print(f"    Q25:    {df_clean['price'].quantile(0.25):.2f}")
    print(f"    Median: {df_clean['price'].median():.2f}")
    print(f"    Q75:    {df_clean['price'].quantile(0.75):.2f}")
    print(f"    Max:    {df_clean['price'].max():.2f}")
    
    # Add city column if not exists
    if 'city' not in df_clean.columns:
        df_clean['city'] = city_name
    
    # Ensure listing_id exists
    if 'listing_id' not in df_clean.columns and 'id' in df_clean.columns:
        df_clean['listing_id'] = df_clean['id']
    
    # Fill missing values for tooltip
    if 'name' in df_clean.columns:
        df_clean['name'] = df_clean['name'].fillna('No Name')
    if 'neighbourhood' in df_clean.columns:
        df_clean['neighbourhood'] = df_clean['neighbourhood'].fillna('Unknown')
    if 'room_type' in df_clean.columns:
        df_clean['room_type'] = df_clean['room_type'].fillna('Unknown')
    
    print(f"  ✓ Data cleaning completed")
    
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
    print(f"\n{'='*70}")
    print(f"CREATING MAP: {city_name}")
    print("="*70)
    
    config = copy.deepcopy(map_config)
    config['config']['mapState']['latitude'] = lat
    config['config']['mapState']['longitude'] = lng
    config['config']['mapState']['zoom'] = zoom
    
    # Create map with height 800px for better visualization
    map_obj = KeplerGl(height=800, config=config)
    map_obj.add_data(data=df, name='listings')
    
    print(f"  ✓ Map created with {len(df):,} listings")
    print(f"  ✓ Center: ({lat}, {lng})")
    print(f"  ✓ Zoom level: {zoom}")
    
    return map_obj


def generate_city_map(csv_path, output_path, city_name, lat, lng, zoom=11):
    """
    Wrapper function to generate map for one city
    """
    print(f"\n{'='*70}")
    print(f"GENERATING: {city_name.upper()}")
    print("="*70)
    
    try:
        # Check if file exists
        if not os.path.exists(csv_path):
            print(f"  ✗ Error: File not found: {csv_path}")
            return False
        
        # Load data
        print(f"  Loading: {csv_path}")
        df = pd.read_csv(csv_path)
        
        # Clean data
        df_clean = clean_data(df, city_name)
        
        # Create map
        map_obj = create_enhanced_map(df_clean, city_name, lat, lng, zoom)
        
        # Create output directory
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        # Save map
        map_obj.save_to_html(file_name=output_path)
        print(f"\n  ✓ SAVED: {output_path}")
        
        return True
        
    except Exception as e:
        print(f"  ✗ ERROR: {e}")
        import traceback
        traceback.print_exc()
        return False


# =============================================================================
# MAIN EXECUTION
# =============================================================================

print("\n" + "="*70)
print("KEPLER.GL MAP GENERATION - AIRBNB PRICE VISUALIZATION")
print("="*70)
print("\nFeatures:")
print("  • Interactive heatmap weighted by price")
print("  • Point layer sized by accommodates capacity")
print("  • Color gradient: Yellow → Orange → Red (Low to High price)")
print("  • Dark theme with 3D buildings")
print("  • Detailed tooltips on hover")
print("  • Price range filter")
print("  • Geocoder and coordinate display")
print("  • Brush tool for selection")

# City configurations
# Note: Kepler.py is in src/Advance/, so paths need to go up 2 levels to root
cities = [
    {
        'name': 'Bangkok',
        'csv': '../../processed/kpi/BangKok/kepler_heatmap.csv',
        'output': '../../figures/BangKok/bangkok_heatmap_by_price.html',
        'lat': 13.7563,
        'lng': 100.5018,
        'zoom': 11
    },
    {
        'name': 'Taipei',
        'csv': '../../processed/kpi/Taipei/kepler_heatmap.csv',
        'output': '../../figures/Taipei/taipei_heatmap_by_price.html',
        'lat': 25.0330,
        'lng': 121.5654,
        'zoom': 11
    },
    {
        'name': 'Singapore',
        'csv': '../../processed/kpi/Singapore/kepler_heatmap.csv',
        'output': '../../figures/Singapore/singapore_heatmap_by_price.html',
        'lat': 1.3521,
        'lng': 103.8198,
        'zoom': 11
    }
]

# Generate maps
results = []
for city in cities:
    success = generate_city_map(
        csv_path=city['csv'],
        output_path=city['output'],
        city_name=city['name'],
        lat=city['lat'],
        lng=city['lng'],
        zoom=city['zoom']
    )
    results.append({'city': city['name'], 'success': success})

# Summary
print("GENERATION SUMMARY")
print("="*70)

for result in results:
    status = "✓ SUCCESS" if result['success'] else "✗ FAILED"
    print(f"  {result['city']:12s} : {status}")

successful = sum(1 for r in results if r['success'])
print(f"\nTotal: {successful}/{len(results)} maps generated successfully")

if successful > 0:
    print("\nAll generated maps can be found in the 'figures' directory.")