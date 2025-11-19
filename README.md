# BTL-Lập-Trình-Xử-Lí-Dữ-Liệu-UET-nhóm-AIT2006-2-4.2

### Cấu trúc thư mục

```bash
├── figures
│   └── README.md
├── processed
│   ├── clean-data
│   │   ├── BangkokProcessed
│   │   │   ├── 19 March, 2025
│   │   │   │   ├── calendar.csv
│   │   │   │   ├── listings.csv
│   │   │   │   ├── listings_gz.csv
│   │   │   │   ├── neighbourhoods.csv
│   │   │   │   └── reference
│   │   │   │       ├── bangkok_neighbourhoods_valid.csv
│   │   │   │       └── bangkok_neighbourhoods_valid.txt
│   │   │   ├── 24 June, 2025
│   │   │   └── 25 December, 2024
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
│   │   ├── git.csv
│   │   └── README.md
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
│       │   ├── File_CSVGZ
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
    │   └── 25 December, 2024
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

50 directories, 101 files
```

### Update 17-11-2025