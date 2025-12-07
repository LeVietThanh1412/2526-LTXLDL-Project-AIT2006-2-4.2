# BTL-Lập-Trình-Xử-Lí-Dữ-Liệu-UET-nhóm-AIT2006-2-4.2

### Cấu trúc thư mục

```bash
.
├── figures
│   ├── BangKok
│   │   ├── 10_kpi_dashboard.pdf
│   │   ├── 11_reviews_per_month.pdf
│   │   ├── 1_median_price_trend.pdf
│   │   ├── 2_occupancy_rate_trend.pdf
│   │   ├── 3_active_listings_trend.pdf
│   │   ├── 4_price_by_room_type.pdf
│   │   ├── 5_room_type_distribution.pdf
│   │   ├── 6_top2_neighbourhoods.pdf
│   │   ├── 7_top5_comparison.pdf
│   │   ├── 8_top5_heatmap.pdf
│   │   └── 9_price_vs_occupancy.pdf
│   ├── README.md
│   ├── Singapore
│   └── Taipei
├── processed
│   ├── clean-data
│   │   ├── BangkokProcessed
│   │   │   ├── 19 March, 2025
│   │   │   │   ├── calendar.csv
│   │   │   │   ├── listings.csv
│   │   │   │   ├── listings_gz.csv
│   │   │   │   ├── neighbourhoods_attributes.csv
│   │   │   │   ├── neighbourhoods.csv
│   │   │   │   ├── neighbourhoods.geojson
│   │   │   │   ├── reviews.csv
│   │   │   │   └── reviews_gz.csv
│   │   │   ├── 24 June, 2025
│   │   │   │   ├── calendar.csv
│   │   │   │   ├── listings.csv
│   │   │   │   ├── listings_gz.csv
│   │   │   │   ├── neighbourhoods_attributes.csv
│   │   │   │   ├── neighbourhoods.csv
│   │   │   │   ├── neighbourhoods.geojson
│   │   │   │   ├── reviews.csv
│   │   │   │   └── reviews_gz.csv
│   │   │   └── 25 December, 2024
│   │   │       ├── calendar.csv
│   │   │       ├── listings.csv
│   │   │       ├── listings_gz.csv
│   │   │       ├── neighbourhoods_attributes.csv
│   │   │       ├── neighbourhoods.csv
│   │   │       ├── neighbourhoods.geojson
│   │   │       ├── reviews.csv
│   │   │       └── reviews_gz.csv
│   │   ├── README.md
│   │   ├── SingaporeProcessed
│   │   │   ├── 21 March, 2025
│   │   │   ├── 25 June, 2025
│   │   │   ├── 28 December, 2024
│   │   │   └── 28 September, 2025
│   │   └── TaipeiProcessed
│   │       ├── 28 March, 2025
│   │       ├── 29 June, 2025
│   │       └── 31 December, 2024
│   ├── CONTRIBUTING.md
│   ├── kpi
│   │   ├── BangKok
│   │   │   ├── bangkok_active_listings.csv
│   │   │   ├── bangkok_kpi_summary.csv
│   │   │   ├── bangkok_median_price.csv
│   │   │   ├── bangkok_occupancy_rate.csv
│   │   │   ├── bangkok_price_by_room_type.csv
│   │   │   ├── bangkok_reviews_per_month.csv
│   │   │   ├── bangkok_room_type_distribution.csv
│   │   │   └── bangkok_top5_neighbourhoods.csv
│   │   ├── Singapore
│   │   └── Taipei
│   └── README.md
├── raw
│   ├── Bangkok
│   │   ├── 19 March, 2025
│   │   │   ├── calendar.csv.gz
│   │   │   ├── listings.csv
│   │   │   ├── listings.csv.gz
│   │   │   ├── neighbourhoods.csv
│   │   │   ├── neighbourhoods.geojson
│   │   │   ├── reviews.csv
│   │   │   └── reviews.csv.gz
│   │   ├── 24 June, 2025
│   │   │   ├── calendar.csv.gz
│   │   │   ├── listings.csv
│   │   │   ├── listings.csv.gz
│   │   │   ├── neighbourhoods.csv
│   │   │   ├── neighbourhoods.geojson
│   │   │   ├── reviews.csv
│   │   │   └── reviews.csv.gz
│   │   └── 25 December, 2024
│   │       ├── calendar.csv.gz
│   │       ├── listings.csv
│   │       ├── listings.csv.gz
│   │       ├── neighbourhoods.csv
│   │       ├── neighbourhoods.geojson
│   │       ├── reviews.csv
│   │       └── reviews.csv.gz
│   ├── README.md
│   ├── Singapore
│   │   ├── 21 March, 2025
│   │   │   ├── calendar.csv.gz
│   │   │   ├── listings.csv
│   │   │   ├── listings.csv.gz
│   │   │   ├── neighbourhoods.csv
│   │   │   ├── neighbourhoods.geojson
│   │   │   ├── reviews.csv
│   │   │   └── reviews.csv.gz
│   │   ├── 25 June, 2025
│   │   │   ├── calendar.csv.gz
│   │   │   ├── listings.csv
│   │   │   ├── listings.csv.gz
│   │   │   ├── neighbourhoods.csv
│   │   │   ├── neighbourhoods.geojson
│   │   │   ├── reviews.csv
│   │   │   └── reviews.csv.gz
│   │   ├── 28 December, 2024
│   │   │   ├── calendar.csv.gz
│   │   │   ├── listings.csv
│   │   │   ├── listings.csv.gz
│   │   │   ├── neighbourhoods.csv
│   │   │   ├── neighbourhoods.geojson
│   │   │   ├── reviews.csv
│   │   │   └── reviews.csv.gz
│   │   └── 28 September, 2025
│   │       ├── calendar.csv.gz
│   │       ├── listings.csv
│   │       ├── listings.csv.gz
│   │       ├── neighbourhoods.csv
│   │       ├── neighbourhoods.geojson
│   │       ├── reviews.csv
│   │       └── reviews.csv.gz
│   └── Taipei
│       ├── 28 March, 2025
│       │   ├── calendar.csv.gz
│       │   ├── listings.csv
│       │   ├── listings.csv.gz
│       │   ├── neighbourhoods.csv
│       │   ├── neighbourhoods.geojson
│       │   ├── reviews.csv
│       │   └── reviews.csv.gz
│       ├── 29 June, 2025
│       │   ├── calendar.csv.gz
│       │   ├── listings.csv
│       │   ├── listings.csv.gz
│       │   ├── neighbourhoods.csv
│       │   ├── neighbourhoods.geojson
│       │   ├── reviews.csv
│       │   └── reviews.csv.gz
│       └── 31 December, 2024
│           ├── calendar.csv.gz
│           ├── listings.csv
│           ├── listings.csv.gz
│           ├── neighbourhoods.csv
│           ├── neighbourhoods.geojson
│           ├── reviews.csv
│           └── reviews.csv.gz
├── README.md
├── reports
│   └── qa_summary.csv
├── requirements.txt
└── src
    ├── Bangkok
    │   ├── 19 March, 2025
    │   │   ├── data_processing_bangkok_calendar.ipynb
    │   │   ├── data_processing_bangkok_listings_gz.ipynb
    │   │   ├── data_processing_bangkok_listings.ipynb
    │   │   ├── data_processing_bangkok_neighbourhoods_geojson.ipynb
    │   │   ├── data_processing_bangkok_neighbourhoods.ipynb
    │   │   ├── data_processing_bangkok_reviews_gz.ipynb
    │   │   ├── data_processing_bangkok_reviews.ipynb
    │   │   └── explore_raw_databangkok_19 March 2025.ipynb
    │   ├── 24 June, 2025
    │   │   ├── data_processing_bangkok_calendar.ipynb
    │   │   ├── data_processing_bangkok_listings_gz.ipynb
    │   │   ├── data_processing_bangkok_listings.ipynb
    │   │   ├── data_processing_bangkok_neighbourhoods_geojson.ipynb
    │   │   ├── data_processing_bangkok_neighbourhoods.ipynb
    │   │   ├── data_processing_bangkok_reviews_gz.ipynb
    │   │   ├── data_processing_bangkok_reviews.ipynb
    │   │   └── explore_raw_databangkok_24 June 2025.ipynb
    │   ├── 25 December, 2024
    │   │   ├── data_processing_bangkok_calendar.ipynb
    │   │   ├── data_processing_bangkok_listings_gz.ipynb
    │   │   ├── data_processing_bangkok_listings.ipynb
    │   │   ├── data_processing_bangkok_neighbourhoods_geojson.ipynb
    │   │   ├── data_processing_bangkok_neighbourhoods.ipynb
    │   │   ├── data_processing_bangkok_reviews_gz.ipynb
    │   │   ├── data_processing_bangkok_reviews.ipynb
    │   │   └── explore_raw_databangkok_25 December 2025.ipynb
    │   ├── KPI
    │   │   └── Bangkok_Kpi.ipynb
    │   └── Visualization
    │       ├── BangKok_Visualization_19 March, 2025.ipynb
    │       ├── BangKok_Visualization_24 June, 2025.ipynb
    │       ├── Bangkok_Visualization_25 December, 2025.ipynb
    │       └── Bangkok_Visualization.ipynb
    ├── data_processing_backup.ipynb
    ├── explore_raw_data.ipynb
    ├── README.md
    ├── Singapore
    │   ├── 21 March, 2025
    │   ├── 25 June, 2025
    │   ├── 28 December, 2024
    │   ├── 28 September, 2025
    │   └── Sep 28th, 2025
    │       └── data_processing_singapore_calendar.ipynb
    ├── summary_kpi.ipynb
    ├── Taipei
    │   ├── 28 March, 2025
    │   ├── 29 June, 2025
    │   ├── 31 December, 2024
    │   └── data_processing_tapei.ipynb
    └── visualization.ipynb

56 directories, 157 files
```

### Update 02-12-2025