from keplergl import KeplerGl
import pandas as pd

# Bangkok
df_bk = pd.read_csv('processed/kpi/BangKok/kepler_heatmap.csv')
map_bk = KeplerGl(height=600, data={'Bangkok': df_bk})
map_bk.save_to_html(file_name='figures/BangKok/bangkok_heatmap_by_price.html')

# Taipei  
df_tp = pd.read_csv('processed/kpi/Taipei/kepler_heatmap.csv')
map_tp = KeplerGl(height=600, data={'Taipei': df_tp})
map_tp.save_to_html(file_name='figures/Taipei/taipei_heatmap_by_price.html')