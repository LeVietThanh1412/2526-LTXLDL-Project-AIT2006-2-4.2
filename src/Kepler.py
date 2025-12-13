import pandas as pd
from keplergl import KeplerGl
import copy  # Thư viện để sao chép cấu hình an toàn

# 1. Cấu hình danh sách các cột muốn hiển thị trong Tooltip
#    Lưu ý: Tên cột ở đây phải khớp chính xác với tên cột trong CSV (sau khi đã clean)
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

# 2. Cấu hình bản đồ gốc (Map configuration)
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
                        "color": [18, 147, 154],
                        "columns": {
                            "lat": "latitude",
                            "lng": "longitude"
                        },
                        "isVisible": True,
                        "visConfig": {
                            "opacity": 0.8,
                            "colorRange": {
                                "name": "Global Warming",
                                "type": "sequential",
                                "category": "Uber",
                                "colors": ["#5A1846", "#900C3F", "#C70039", "#E3611C", "#F1920E", "#FFC300"]
                            },
                            "radius": 20
                        }
                    }
                },
                {
                    "type": "point",
                    "config": {
                        "dataId": "listings",
                        "label": "Listings Points",
                        "color": [23, 184, 190],
                        "columns": {
                            "lat": "latitude",
                            "lng": "longitude"
                        },
                        "isVisible": True,
                        "visConfig": {
                            "radius": 5,
                            "fixedRadius": False,
                            "opacity": 0.6,
                            "outline": False,
                            "thickness": 2,
                            "colorRange": {
                                "name": "Global Warming",
                                "type": "sequential",
                                "category": "Uber",
                                "colors": ["#5A1846", "#900C3F", "#C70039", "#E3611C", "#F1920E", "#FFC300"]
                            }
                        }
                    }
                }
            ],
            "interactionConfig": {
                "tooltip": {
                    "fieldsToShow": {
                        "listings": columns_to_show  # Áp dụng danh sách cột tại đây
                    },
                    "enabled": True
                },
                "brush": {"size": 0.5, "enabled": False}
            }
        },
        "mapState": {
            "bearing": 0,
            "dragRotate": False,
            "pitch": 0,
            "zoom": 11, # Mức zoom mặc định
            "isSplit": False
        }
    }
}

# --- Hàm hỗ trợ làm sạch dữ liệu ---
def clean_data(df):
    """
    Hàm này chuẩn hóa tên cột và kiểu dữ liệu để tránh lỗi hiển thị trên Kepler
    """
    # 1. Xóa khoảng trắng thừa trong tên cột (VD: " latitude" -> "latitude")
    df.columns = df.columns.str.strip()
    
    # 2. Ép kiểu dữ liệu Latitude/Longitude về số thực (Float)
    # errors='coerce' biến giá trị lỗi thành NaN để dễ lọc
    df['latitude'] = pd.to_numeric(df['latitude'], errors='coerce')
    df['longitude'] = pd.to_numeric(df['longitude'], errors='coerce')
    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    
    # 3. Xóa các dòng bị rỗng tọa độ (nếu có) để tránh lỗi map
    df_clean = df.dropna(subset=['latitude', 'longitude']).copy()
    
    return df_clean

# --- Xử lý dữ liệu cho từng thành phố ---

# 1. Bangkok
print("Generating Bangkok heatmap...")
try:
    df_bk = pd.read_csv('processed/kpi/BangKok/kepler_heatmap.csv')
    df_bk = clean_data(df_bk)  # GỌI HÀM CLEAN DATA
    
    # Sử dụng deepcopy để đảm bảo cấu hình không bị dính dáng giữa các thành phố
    config_bk = copy.deepcopy(map_config)
    config_bk['config']['mapState']['latitude'] = 13.7563
    config_bk['config']['mapState']['longitude'] = 100.5018
    
    map_bk = KeplerGl(height=600, config=config_bk)
    map_bk.add_data(data=df_bk, name='listings')
    map_bk.save_to_html(file_name='figures/BangKok/bangkok_heatmap_by_price.html')
    print("Bangkok map saved successfully.")
except Exception as e:
    print(f"Error processing Bangkok: {e}")

# 2. Taipei
print("Generating Taipei heatmap...")
try:
    df_tp = pd.read_csv('processed/kpi/Taipei/kepler_heatmap.csv')
    df_tp = clean_data(df_tp)  # GỌI HÀM CLEAN DATA
    
    config_tp = copy.deepcopy(map_config)
    config_tp['config']['mapState']['latitude'] = 25.0330
    config_tp['config']['mapState']['longitude'] = 121.5654
    
    map_tp = KeplerGl(height=600, config=config_tp)
    map_tp.add_data(data=df_tp, name='listings')
    map_tp.save_to_html(file_name='figures/Taipei/taipei_heatmap_by_price.html')
    print("Taipei map saved successfully.")
except Exception as e:
    print(f"Error processing Taipei: {e}")

# 3. Singapore
print("Generating Singapore heatmap...")
try:
    df_sp = pd.read_csv('processed/kpi/Singapore/kepler_heatmap.csv')
    df_sp = clean_data(df_sp)  # GỌI HÀM CLEAN DATA
    
    config_sp = copy.deepcopy(map_config)
    config_sp['config']['mapState']['latitude'] = 1.3521
    config_sp['config']['mapState']['longitude'] = 103.8198
    
    map_sp = KeplerGl(height=600, config=config_sp)
    map_sp.add_data(data=df_sp, name='listings')
    map_sp.save_to_html(file_name='figures/Singapore/singapore_heatmap_by_price.html')
    print("Singapore map saved successfully.")
except Exception as e:
    print(f"Error processing Singapore: {e}")

print("\nAll maps generated successfully!")