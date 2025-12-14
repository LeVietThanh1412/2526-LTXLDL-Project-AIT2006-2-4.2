import pandas as pd
import folium
import json
import os

"""
FOLIUM CHOROPLETH MAP GENERATOR
Tạo bản đồ tô màu theo khu vực (neighbourhood) - HIỂN THỊ TẤT CẢ KHU VỰC
"""

print("="*70)
print("BẢN ĐỒ PHÂN BỐ GIÁ THEO KHU VỰC - FOLIUM CHOROPLETH")
print("="*70)

def create_choropleth_map(city_name, geojson_path, listings_csv_path, output_path, 
                          center_lat, center_lng, zoom=11):
    """
    Tạo Folium Choropleth map cho một city - Hiển thị TẤT CẢ khu vực
    
    Parameters:
    - city_name: Tên thành phố
    - geojson_path: Đường dẫn đến file neighbourhoods.geojson
    - listings_csv_path: Đường dẫn đến file listings_gz.csv (dữ liệu đầy đủ)
    - output_path: Đường dẫn lưu HTML
    - center_lat, center_lng: Tọa độ trung tâm
    - zoom: Mức zoom
    """
    print(f"\n{'='*70}")
    print(f"ĐANG XỬ LÝ: {city_name.upper()}")
    print("="*70)
    
    # Load GeoJSON
    if not os.path.exists(geojson_path):
        print(f"  [X] Không tìm thấy GeoJSON: {geojson_path}")
        return False
    
    with open(geojson_path, 'r', encoding='utf-8') as f:
        geo_data = json.load(f)
    
    print(f"  [OK] Đã load GeoJSON: {len(geo_data['features'])} khu vực")
    
    # Load listings data (full dataset)
    if not os.path.exists(listings_csv_path):
        print(f"  [X] Không tìm thấy Listings CSV: {listings_csv_path}")
        return False
    
    listings_data = pd.read_csv(listings_csv_path)
    
    # Calculate median price for ALL neighbourhood_cleansed (khớp với GeoJSON key)
    # Filter: only listings with valid price (> 0) and neighbourhood_cleansed
    valid_listings = listings_data[
        (listings_data['price'] > 0) & 
        (listings_data['neighbourhood_cleansed'].notna())
    ]
    
    price_data = valid_listings.groupby('neighbourhood_cleansed').agg({
        'price': 'median',
        'listing_id': 'count'  # Count number of listings
    }).reset_index()
    price_data.columns = ['neighbourhood', 'median_price', 'num_listings']
    
    print(f"  [OK] Đã load dữ liệu: {len(valid_listings):,} listings")
    print(f"  [OK] Tính giá cho: {len(price_data)} khu vực")
    print(f"    Khoảng giá: {price_data['median_price'].min():.2f} - {price_data['median_price'].max():.2f}")
    
    # Create base map
    m = folium.Map(
        location=[center_lat, center_lng],
        zoom_start=zoom,
        tiles='OpenStreetMap',
        control_scale=True
    )
    
    # Currency unit
    unit = 'THB' if city_name == 'Bangkok' else 'SGD' if city_name == 'Singapore' else 'TWD'
    
    # Add title with detailed info box (NO ICONS)
    title_html = f'''
    <div style="position: fixed; 
                top: 10px; left: 50px; width: 520px; 
                background-color: white; border: 3px solid #e74c3c; z-index: 9999; 
                font-size: 14px; padding: 20px; border-radius: 10px; box-shadow: 3px 3px 10px rgba(0,0,0,0.4);">
        <h2 style="margin: 0 0 15px 0; color: #2c3e50; text-align: center; border-bottom: 2px solid #e74c3c; padding-bottom: 10px;">
            {city_name} Airbnb - Phân Bố Giá Median
        </h2>
        <div style="font-size: 13px; color: #555; line-height: 1.8;">
            <div style="display: flex; justify-content: space-between; padding: 5px 0; border-bottom: 1px solid #eee;">
                <span><b>Tổng số khu vực:</b></span>
                <span style="color: #e74c3c; font-weight: bold;">{len(geo_data['features'])} khu vực</span>
            </div>
            <div style="display: flex; justify-content: space-between; padding: 5px 0; border-bottom: 1px solid #eee;">
                <span><b>Có dữ liệu giá:</b></span>
                <span style="color: #27ae60; font-weight: bold;">{len(price_data)} khu vực ({len(price_data)/len(geo_data['features'])*100:.1f}%)</span>
            </div>
            <div style="display: flex; justify-content: space-between; padding: 5px 0; border-bottom: 1px solid #eee;">
                <span><b>Tổng số listings:</b></span>
                <span style="color: #9b59b6; font-weight: bold;">{price_data['num_listings'].sum():,} listings</span>
            </div>
            <div style="display: flex; justify-content: space-between; padding: 5px 0; border-bottom: 1px solid #eee;">
                <span><b>Giá thấp nhất:</b></span>
                <span style="color: #f39c12; font-weight: bold;">{price_data['median_price'].min():.2f} {unit}</span>
            </div>
            <div style="display: flex; justify-content: space-between; padding: 5px 0; border-bottom: 1px solid #eee;">
                <span><b>Giá cao nhất:</b></span>
                <span style="color: #e74c3c; font-weight: bold;">{price_data['median_price'].max():.2f} {unit}</span>
            </div>
            <div style="display: flex; justify-content: space-between; padding: 5px 0;">
                <span><b>Giá trung bình:</b></span>
                <span style="color: #3498db; font-weight: bold;">{price_data['median_price'].mean():.2f} {unit}</span>
            </div>
        </div>
        <div style="margin-top: 12px; padding: 10px; background-color: #fff3cd; border-radius: 5px; font-size: 11px; color: #856404; text-align: center;">
            <i>Di chuột để xem tên khu vực - Click để xem chi tiết</i>
        </div>
    </div>
    '''
    m.get_root().html.add_child(folium.Element(title_html))
    
    # Create Choropleth layer
    folium.Choropleth(
        geo_data=geo_data,
        name='Median Price by Neighbourhood',
        data=price_data,
        columns=['neighbourhood', 'median_price'],
        key_on='feature.properties.neighbourhood',
        fill_color='YlOrRd',  # Yellow-Orange-Red (giống ảnh)
        fill_opacity=0.7,
        line_opacity=0.8,
        line_weight=2,
        line_color='white',
        legend_name=f'Median Price ({unit})',
        nan_fill_color='lightgray',
        nan_fill_opacity=0.3,
        highlight=True
    ).add_to(m)
    
    print(f"  [OK] Added Choropleth layer")
    
    # Create price lookup dictionaries
    price_dict = price_data.set_index('neighbourhood')['median_price'].to_dict()
    count_dict = price_data.set_index('neighbourhood')['num_listings'].to_dict()
    
    # Add GeoJson layer with tooltips and popups for ALL neighbourhoods
    style_function = lambda x: {
        'fillColor': 'transparent',
        'color': 'transparent',
        'weight': 0,
        'fillOpacity': 0
    }
    
    for feature in geo_data['features']:
        name = feature['properties']['neighbourhood']
        price = price_dict.get(name, None)
        num_listings = count_dict.get(name, 0)
        
        # Tooltip for ALL neighbourhoods (with or without price)
        if price is not None:
            tooltip_text = f"<b style='font-size: 14px;'>{name}</b><br><span style='color: #e74c3c; font-size: 13px; font-weight: bold;'>{price:.2f} {unit}</span>"
            
            # Detailed popup (click) - NO ICONS
            popup_html = f"""
            <div style="font-family: 'Segoe UI', Arial; min-width: 300px;">
                <h3 style="margin: 0 0 15px 0; color: #2c3e50; border-bottom: 3px solid #e74c3c; padding-bottom: 10px; text-align: center;">
                    {name}
                </h3>
                <table style="width: 100%; margin-top: 10px; border-collapse: collapse;">
                    <tr style="background-color: #fff3cd;">
                        <td style="padding: 12px; font-weight: bold; color: #555; border: 1px solid #ddd;">Giá Median:</td>
                        <td style="padding: 12px; text-align: right; color: #e74c3c; font-size: 22px; font-weight: bold; border: 1px solid #ddd;">
                            {price:.2f} {unit}
                        </td>
                    </tr>
                    <tr style="background-color: #f8f9fa;">
                        <td style="padding: 12px; font-weight: bold; color: #555; border: 1px solid #ddd;">Số listings:</td>
                        <td style="padding: 12px; text-align: right; font-weight: bold; border: 1px solid #ddd; color: #9b59b6;">{num_listings:,}</td>
                    </tr>
                    <tr style="background-color: #fff;">
                        <td style="padding: 12px; font-weight: bold; color: #555; border: 1px solid #ddd;">Đơn vị tiền tệ:</td>
                        <td style="padding: 12px; text-align: right; font-weight: bold; border: 1px solid #ddd; color: #3498db;">{unit}</td>
                    </tr>
                    <tr style="background-color: #f8f9fa;">
                        <td style="padding: 12px; font-weight: bold; color: #555; border: 1px solid #ddd;">Khu vực:</td>
                        <td style="padding: 12px; text-align: right; font-weight: bold; border: 1px solid #ddd; color: #27ae60;">{name}</td>
                    </tr>
                </table>
                <div style="margin-top: 15px; padding: 12px; background-color: #e8f5e9; border-left: 4px solid #27ae60; border-radius: 4px; font-size: 12px; color: #2e7d32;">
                    <b>Giải thích:</b> Giá median (giá trung vị) của {num_listings:,} listings Airbnb trong khu vực <b>{name}</b>. 
                    Giá median tốt hơn giá trung bình vì không bị ảnh hưởng bởi các giá trị ngoại lai.
                </div>
                <div style="margin-top: 10px; padding: 10px; background-color: #fff3cd; border-radius: 4px; font-size: 11px; color: #856404; text-align: center;">
                    <i>Dữ liệu được tính từ snapshot mới nhất</i>
                </div>
            </div>
            """
        else:
            # No price data available
            tooltip_text = f"<b style='font-size: 14px;'>{name}</b><br><span style='color: #95a5a6; font-size: 12px;'>Không có dữ liệu</span>"
            
            popup_html = f"""
            <div style="font-family: 'Segoe UI', Arial; min-width: 280px;">
                <h3 style="margin: 0 0 15px 0; color: #7f8c8d; border-bottom: 3px solid #95a5a6; padding-bottom: 10px; text-align: center;">
                    {name}
                </h3>
                <div style="padding: 20px; background-color: #ecf0f1; border-radius: 5px; text-align: center;">
                    <div style="font-size: 16px; font-weight: bold; color: #7f8c8d; margin-bottom: 10px;">
                        Không có dữ liệu giá
                    </div>
                    <div style="font-size: 12px; color: #95a5a6; line-height: 1.6;">
                        Khu vực <b>{name}</b> chưa có listings Airbnb hoặc chưa được thu thập dữ liệu trong snapshot này.
                    </div>
                </div>
                <div style="margin-top: 15px; padding: 10px; background-color: #d6eaf8; border-left: 4px solid #3498db; border-radius: 4px; font-size: 11px; color: #21618c;">
                    <i>Khu vực có màu xám trên bản đồ là những khu vực không có dữ liệu</i>
                </div>
            </div>
            """
        
        folium.GeoJson(
            feature,
            style_function=style_function,
            tooltip=folium.Tooltip(tooltip_text, sticky=False),
            popup=folium.Popup(popup_html, max_width=350)
        ).add_to(m)
    
    print(f"  [OK] Đã thêm tooltips và popups chi tiết cho {len(geo_data['features'])} khu vực")
    print(f"    - {len(price_data)} khu vực có dữ liệu giá")
    print(f"    - {len(geo_data['features']) - len(price_data)} khu vực không có dữ liệu")
    
    # Save map
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    m.save(output_path)
    
    print(f"  [OK] ĐÃ LƯU: {output_path}")
    print(f"\n  THỐNG KÊ BẢN ĐỒ:")
    print(f"     - Tổng số khu vực: {len(geo_data['features'])}")
    print(f"     - Khu vực có dữ liệu: {len(price_data)} ({len(price_data)/len(geo_data['features'])*100:.1f}%)")
    print(f"     - Tổng số listings: {price_data['num_listings'].sum():,}")
    print(f"     - Khu vực không có dữ liệu: {len(geo_data['features']) - len(price_data)}")
    print(f"     - Giá thấp nhất: {price_data['median_price'].min():.2f} {unit}")
    print(f"     - Giá cao nhất: {price_data['median_price'].max():.2f} {unit}")
    print(f"     - Giá trung bình: {price_data['median_price'].mean():.2f} {unit}")
    
    return True


# =============================================================================
# MAIN EXECUTION
# =============================================================================

print("\n" + "="*70)
print("TẠO BẢN ĐỒ FOLIUM CHOROPLETH")
print("="*70)
print("\nBản đồ này hiển thị giá median cho TẤT CẢ khu vực trong thành phố")
print("Tất cả các khu vực đều có tooltip và popup chi tiết")
print("Khu vực không có dữ liệu sẽ hiển thị màu xám")

# City configurations
cities = [
    {
        'name': 'Bangkok',
        'geojson': '../../raw/Bangkok/24 June, 2025/neighbourhoods.geojson',
        'listings_csv': '../../processed/clean-data/BangkokProcessed/24 June, 2025/listings_gz.csv',
        'output': '../../figures/BangKok/bangkok_choropleth_price_map.html',
        'lat': 13.7563,
        'lng': 100.5018,
        'zoom': 11
    },
    {
        'name': 'Singapore',
        'geojson': '../../raw/Singapore/25 June, 2025/neighbourhoods.geojson',
        'listings_csv': '../../processed/clean-data/SingaporeProcessed/25 June, 2025/listings_gz.csv',
        'output': '../../figures/Singapore/singapore_choropleth_price_map.html',
        'lat': 1.3521,
        'lng': 103.8198,
        'zoom': 11
    },
    {
        'name': 'Taipei',
        'geojson': '../../raw/Taipei/29 June, 2025/neighbourhoods.geojson',
        'listings_csv': '../../processed/clean-data/TaipeiProcessed/29 June, 2025/listings_gz.csv',
        'output': '../../figures/Taipei/taipei_choropleth_price_map.html',
        'lat': 25.0330,
        'lng': 121.5654,
        'zoom': 11
    }
]

# Generate maps
results = []
for city in cities:
    success = create_choropleth_map(
        city_name=city['name'],
        geojson_path=city['geojson'],
        listings_csv_path=city['listings_csv'],
        output_path=city['output'],
        center_lat=city['lat'],
        center_lng=city['lng'],
        zoom=city['zoom']
    )
    results.append({'city': city['name'], 'success': success})

# Summary
print("\n" + "="*70)
print("TỔNG KẾT")
print("="*70)

for result in results:
    status = "[OK] THÀNH CÔNG" if result['success'] else "[X] THẤT BẠI"
    print(f"  {result['city']:12s} : {status}")

successful = sum(1 for r in results if r['success'])
print(f"\nTổng cộng: {successful}/{len(results)} bản đồ choropleth đã được tạo")

if successful > 0:
    print("\n" + "="*70)
    print("HƯỚNG DẪN SỬ DỤNG BẢN ĐỒ")
    print("="*70)
    print("\n1. MỞ BẢN ĐỒ:")
    print("   - Double-click vào file HTML")
    print("   - Hoặc mở bằng trình duyệt web")
    
    print("\n2. TƯƠNG TÁC:")
    print("   - Di chuột (Hover): Xem tên khu vực và giá")
    print("   - Click: Xem popup chi tiết đầy đủ")
    print("   - Zoom: Cuộn chuột hoặc nút +/- trên bản đồ")
    print("   - Di chuyển: Click và kéo bản đồ")
    
    print("\n3. Ý NGHĨA MÀU SẮC:")
    print("   - Vàng nhạt:  Khu vực giá thấp (rẻ)")
    print("   - Cam:        Khu vực giá trung bình")
    print("   - Đỏ đậm:     Khu vực giá cao (đắt)")
    print("   - Xám:        Không có dữ liệu")
    
    print("\n4. THÔNG TIN HIỂN THỊ:")
    print("   - Tất cả khu vực đều có tooltip (di chuột)")
    print("   - Tất cả khu vực đều có popup chi tiết (click)")
    print("   - Khu vực không có dữ liệu vẫn hiển thị thông tin")
    print("   - Hiển thị số lượng listings cho mỗi khu vực")
    
    print("\n5. FILE ĐÃ TẠO:")
    for city in cities:
        if os.path.exists(city['output']):
            print(f"   - {city['output']}")

print("\n" + "="*70)
print("COMPLETED!")
print("="*70 + "\n")
