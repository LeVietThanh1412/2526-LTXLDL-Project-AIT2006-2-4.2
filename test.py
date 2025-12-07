{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "96760b53",
   "metadata": {},
   "source": [
    "# Thư viện\n",
    "Import các thư viện cần dùng cho bài tập lớn"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "e633ec21",
   "metadata": {},
   "outputs": [],
   "source": [
    "import os\n",
    "import geopandas as gpd\n",
    "import numpy as np\n",
    "import pandas as pd\n",
    "import matplotlib.pyplot as plt\n",
    "import matplotlib.dates as mdates\n",
    "from sklearn.linear_model import LinearRegression, Ridge\n",
    "from sklearn.model_selection import train_test_split\n",
    "from sklearn.metrics import r2_score, mean_squared_error\n",
    "import seaborn as sns\n",
    "import shutil\n",
    "from pandas.plotting import register_matplotlib_converters\n",
    "register_matplotlib_converters()\n",
    "%matplotlib inline\n",
    "\n",
    "print(os.getcwd()) "
   ]
  },
  {
   "cell_type": "markdown",
   "id": "88318556",
   "metadata": {},
   "source": [
    "# Các hàm built-in nhanh"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "a7aa4a90",
   "metadata": {},
   "source": [
    "### Đọc dữ liệu đầu vào"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "eb1ec45d",
   "metadata": {},
   "outputs": [],
   "source": [
    "def safe_read_csv(path, fix_id=True):\n",
    "    \"\"\"Đọc file CSV hoặc CSV.GZ an toàn\"\"\"\n",
    "    if os.path.exists(path):\n",
    "        print(f\"Đang đọc: {path}\")\n",
    "        df = pd.read_csv(\n",
    "            path,\n",
    "            on_bad_lines='skip',      # Bỏ qua dòng lỗi\n",
    "            engine='python',          # Engine linh hoạt hơn\n",
    "            quotechar='\"',            # Xử lý dấu nháy kép\n",
    "            escapechar='\\\\'           # Xử lý ký tự escape\n",
    "        )\n",
    "        # Xóa khoảng trắng đầu/cuối cột\n",
    "        df.columns = df.columns.str.strip()\n",
    "        # Nếu có cột id, đổi thành listing_id\n",
    "        if fix_id and 'id' in df.columns:\n",
    "            df.rename(columns={'id': 'listing_id'}, inplace=True)\n",
    "        return df\n",
    "    else:\n",
    "        print(f\"Không tìm thấy file: {path}\")\n",
    "        return None"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "29629405",
   "metadata": {},
   "source": [
    "### Lưu file khi đã xử lí xong"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "42fe82fa",
   "metadata": {},
   "outputs": [],
   "source": [
    "def save_file_processed(df, file_path):\n",
    "    try:\n",
    "        # 1. Kiểm tra xem file đã tồn tại chưa\n",
    "        if os.path.exists(file_path):\n",
    "            print(f\"File đã tồn tại, đang xóa file cũ: {file_path}\")\n",
    "            os.remove(file_path)  # 2. Xóa file cũ\n",
    "        \n",
    "        # 3. Lưu file mới\n",
    "        df.to_csv(file_path, index=False)\n",
    "        print(f\"Đã lưu file mới thành công tại: {file_path}\")\n",
    "\n",
    "    except OSError as e:\n",
    "        # Lỗi có thể xảy ra khi xóa (ví dụ: file đang được mở) \n",
    "        # hoặc khi lưu (ví dụ: không có quyền ghi)\n",
    "        print(f\"LỖI: Không thể xử lý file tại {file_path}.\")\n",
    "        print(f\"Nguyên nhân: {e}\")\n",
    "    except Exception as e:\n",
    "        # Bắt các lỗi chung khác\n",
    "        print(f\"LỖI KHÔNG XÁC ĐỊNH: {e}\")"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "4b4f0c61",
   "metadata": {},
   "source": [
    "### Quickoverview\n",
    "Xem qua nhanh các bản ghi"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "ff7b8aad",
   "metadata": {},
   "outputs": [],
   "source": [
    "def quick_overview(df, name=\"DataFrame\"):\n",
    "    \"\"\"Hiển thị tổng quan nhanh về DataFrame\"\"\"\n",
    "    print(f\"=== Tổng quan về {name} ===\")\n",
    "    print(f\"Số dòng: {df.shape[0]}, Số cột: {df.shape[1]}\")\n",
    "    print(\"\\nThông tin cột:\")\n",
    "    print(df.info())\n",
    "    print(\"\\n5 dòng đầu tiên:\")\n",
    "    display(df.head())\n",
    "    print(\"\\nMô tả thống kê:\")\n",
    "    print(df.describe(include='all'))\n",
    "    print(\"\\nGiá trị null trong mỗi cột:\")\n",
    "    print(df.isnull().sum())\n",
    "    print(\"\\n=========================\\n\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "9e5bdf53",
   "metadata": {},
   "outputs": [],
   "source": [
    "# === TAIPEI (28 March, 2025) ===\n",
    "TAIPEI_PATH = \"../../../raw/Taipei/28 March, 2025\"\n",
    "taipei_calendar = safe_read_csv(f\"{TAIPEI_PATH}/calendar.csv.gz\")\n",
    "print(\"\\nĐọc dữ liệu Taipei hoàn tất!\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "3adf1813",
   "metadata": {},
   "outputs": [],
   "source": [
    "quick_overview(taipei_calendar, \"Taipei Calendar\")\n",
    "taipei_calendar_clean = taipei_calendar.copy()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "03f80a2a",
   "metadata": {},
   "outputs": [],
   "source": [
    "# === Bước 1: Khởi tạo QA Flags ===\n",
    "print(\"\\n=== Bước 1: Khởi tạo QA Flags ===\")\n",
    "taipei_calendar_clean['qa_flag'] = 'PASS'\n",
    "taipei_calendar_clean['qa_reason'] = ''\n",
    "\n",
    "print(f\"Đã tạo 2 cột:\")\n",
    "print(f\"  - qa_flag: PASS (mặc định)\")\n",
    "print(f\"  - qa_reason: '' (trống)\")\n",
    "print(f\"\\nShape hiện tại: {taipei_calendar_clean.shape}\")\n",
    "print(f\"Cột mới: {list(taipei_calendar_clean.columns[-2:])}\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "022658ca",
   "metadata": {},
   "outputs": [],
   "source": [
    "# === Bước 2: Chuyển đổi kiểu dữ liệu ===\n",
    "print(\"\\n=== Bước 2: Chuyển đổi kiểu dữ liệu ===\")\n",
    "\n",
    "# 2.1: Convert date sang datetime\n",
    "taipei_calendar_clean['date'] = pd.to_datetime(taipei_calendar_clean['date'], errors='coerce')\n",
    "print(f\"date: {taipei_calendar_clean['date'].dtype}\")\n",
    "\n",
    "# 2.2: Convert listing_id sang int64\n",
    "taipei_calendar_clean['listing_id'] = pd.to_numeric(taipei_calendar_clean['listing_id'], errors='coerce').fillna(0).astype('int64')\n",
    "print(f\"listing_id: {taipei_calendar_clean['listing_id'].dtype}\")\n",
    "\n",
    "# 2.3: Convert available sang boolean\n",
    "taipei_calendar_clean['available'] = taipei_calendar_clean['available'].map({'t': True, 'f': False})\n",
    "print(f\"available: {taipei_calendar_clean['available'].dtype}\")\n",
    "\n",
    "# 2.4: Convert minimum_nights, maximum_nights sang int64\n",
    "for col in ['minimum_nights', 'maximum_nights']:\n",
    "    if col in taipei_calendar_clean.columns:\n",
    "        taipei_calendar_clean[col] = pd.to_numeric(taipei_calendar_clean[col], errors='coerce').fillna(0).astype('int64')\n",
    "        print(f\"{col}: {taipei_calendar_clean[col].dtype}\")\n",
    "\n",
    "print(\"\\nHoàn tất chuyển đổi kiểu dữ liệu!\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "98e92aa5",
   "metadata": {},
   "outputs": [],
   "source": [
    "# === Bước 3: Clean price columns ===\n",
    "print(\"\\n=== Bước 3: Clean price columns ===\")\n",
    "\n",
    "price_cols = ['price', 'adjusted_price']\n",
    "\n",
    "for col in price_cols:\n",
    "    if col in taipei_calendar_clean.columns:\n",
    "        print(f\"  Cleaning: {col}\")\n",
    "        \n",
    "        # 1. Xóa ký tự $ và dấu phẩy\n",
    "        taipei_calendar_clean[col] = taipei_calendar_clean[col].astype(str).str.replace('$', '', regex=False)\n",
    "        taipei_calendar_clean[col] = taipei_calendar_clean[col].str.replace(',', '', regex=False)\n",
    "        \n",
    "        # 2. Convert sang float\n",
    "        taipei_calendar_clean[col] = pd.to_numeric(taipei_calendar_clean[col], errors='coerce')\n",
    "        \n",
    "        print(f\"  {col}: {taipei_calendar_clean[col].dtype}, Sample: {taipei_calendar_clean[col].iloc[0:3].tolist()}\")\n",
    "\n",
    "print(\"\\nHoàn tất clean price!\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "0ff21435",
   "metadata": {},
   "outputs": [],
   "source": [
    "# === Bước 4: Gắn cờ QA ===\n",
    "print(\"\\n=== Bước 4: Gắn cờ QA ===\")\n",
    "\n",
    "# 4.1: Date null\n",
    "mask_date_null = taipei_calendar_clean['date'].isna()\n",
    "if mask_date_null.sum() > 0:\n",
    "    taipei_calendar_clean.loc[mask_date_null, 'qa_flag'] = 'FAIL'\n",
    "    taipei_calendar_clean.loc[mask_date_null, 'qa_reason'] += 'date_null;'\n",
    "    print(f\"date_null: {mask_date_null.sum()} dòng → FAIL\")\n",
    "\n",
    "# 4.2: Price null (WARNING - đã xử lý)\n",
    "mask_price_null = taipei_calendar_clean['price'].isna()\n",
    "if mask_price_null.sum() > 0:\n",
    "    taipei_calendar_clean.loc[mask_price_null & (taipei_calendar_clean['qa_flag'] == 'PASS'), 'qa_flag'] = 'WARNING'\n",
    "    taipei_calendar_clean.loc[mask_price_null, 'qa_reason'] += 'price_null;'\n",
    "    print(f\"price_null: {mask_price_null.sum()} dòng → WARNING\")\n",
    "\n",
    "# 4.3: Price outliers (> 50000)\n",
    "mask_price_outlier = taipei_calendar_clean['price'] > 50000\n",
    "if mask_price_outlier.sum() > 0:\n",
    "    taipei_calendar_clean.loc[mask_price_outlier & (taipei_calendar_clean['qa_flag'] == 'PASS'), 'qa_flag'] = 'WARNING'\n",
    "    taipei_calendar_clean.loc[mask_price_outlier, 'qa_reason'] += 'price_outlier;'\n",
    "    print(f\"price_outlier (>50000): {mask_price_outlier.sum()} dòng → WARNING\")\n",
    "\n",
    "# Xóa dấu ; cuối cùng\n",
    "taipei_calendar_clean['qa_reason'] = taipei_calendar_clean['qa_reason'].str.rstrip(';')\n",
    "\n",
    "print(f\"\\nTổng kết:\")\n",
    "print(f\"   FAIL: {(taipei_calendar_clean['qa_flag'] == 'FAIL').sum()}\")\n",
    "print(f\"   WARNING: {(taipei_calendar_clean['qa_flag'] == 'WARNING').sum()}\")\n",
    "print(f\"   PASS: {(taipei_calendar_clean['qa_flag'] == 'PASS').sum()}\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "c7b33cd7",
   "metadata": {},
   "outputs": [],
   "source": [
    "# === Bước 5: Xuất báo cáo QA ===\n",
    "print(\"\\n=== Bước 5: Xuất báo cáo QA ===\")\n",
    "\n",
    "# 5.1: Tạo bảng tổng hợp QA flags\n",
    "qa_summary = taipei_calendar_clean.groupby(['qa_flag', 'qa_reason']).size().reset_index(name='count')\n",
    "qa_summary['percentage'] = (qa_summary['count'] / len(taipei_calendar_clean) * 100).round(2)\n",
    "qa_summary['city'] = 'Taipei'\n",
    "qa_summary['snapshot_date'] = '2025-03-28'\n",
    "qa_summary['file_type'] = 'calendar.csv'\n",
    "\n",
    "# 5.2: In preview báo cáo\n",
    "print(\"\\nBáo cáo QA:\")\n",
    "print(qa_summary[['qa_flag', 'qa_reason', 'count', 'percentage']].to_string(index=False))\n",
    "\n",
    "# 5.3: Lưu hoặc APPEND vào file\n",
    "qa_output = \"../../../reports/qa_summary.csv\"\n",
    "os.makedirs(os.path.dirname(qa_output), exist_ok=True)\n",
    "\n",
    "if os.path.exists(qa_output):\n",
    "    try:\n",
    "        existing_qa = pd.read_csv(qa_output)\n",
    "        # Loại bỏ dòng trùng (nếu chạy lại)\n",
    "        existing_qa = existing_qa[\n",
    "            ~((existing_qa['city'] == 'Taipei') & \n",
    "              (existing_qa['snapshot_date'] == '2025-03-28') &\n",
    "              (existing_qa['file_type'] == 'calendar.csv'))\n",
    "        ]\n",
    "        qa_summary = pd.concat([existing_qa, qa_summary], ignore_index=True)\n",
    "        print(f\"\\nĐã append vào file existing\")\n",
    "    except Exception as e:\n",
    "        print(f\"\\nKhông đọc được file existing: {e}\")\n",
    "\n",
    "qa_summary.to_csv(qa_output, index=False, mode='w')\n",
    "print(f\"\\nĐã lưu báo cáo QA tại: {qa_output}\")\n",
    "print(f\"Tổng số dòng: {len(qa_summary)}\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "a717f9f4",
   "metadata": {},
   "outputs": [],
   "source": [
    "# === Bước 6: Tổng kết Final ===\n",
    "print(\"\\n=== Bước 6: Tổng kết Final ===\")\n",
    "\n",
    "print(\"\\n1. Tổng quan QA Flags:\")\n",
    "qa_counts = taipei_calendar_clean['qa_flag'].value_counts()\n",
    "print(qa_counts)\n",
    "print(f\"\\nTỷ lệ:\")\n",
    "for flag in ['PASS', 'WARNING', 'FAIL']:\n",
    "    count = qa_counts.get(flag, 0)\n",
    "    pct = count / len(taipei_calendar_clean) * 100\n",
    "    print(f\"  - {flag}: {pct:.2f}%\")\n",
    "\n",
    "print(\"\\n2. Kiểm tra null còn lại:\")\n",
    "null_summary = taipei_calendar_clean.isnull().sum()\n",
    "null_cols = null_summary[null_summary > 0]\n",
    "if len(null_cols) > 0:\n",
    "    print(\"Còn null:\")\n",
    "    print(null_cols)\n",
    "else:\n",
    "    print(\"Không còn null\")\n",
    "\n",
    "print(\"\\n3. Shape final:\")\n",
    "print(f\"  - Số dòng: {taipei_calendar_clean.shape[0]}\")\n",
    "print(f\"  - Số cột: {taipei_calendar_clean.shape[1]}\")\n",
    "\n",
    "print(\"\\n4. Kiểu dữ liệu:\")\n",
    "print(taipei_calendar_clean.dtypes)\n",
    "\n",
    "print(\"\\n5. Sample 3 dòng:\")\n",
    "print(taipei_calendar_clean[['listing_id', 'date', 'available', 'price', 'qa_flag']].head(3))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "0d50ed4b",
   "metadata": {},
   "outputs": [],
   "source": [
    "quick_overview(taipei_calendar_clean, \"Taipei Calendar Cleaned\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "c47defef",
   "metadata": {},
   "outputs": [],
   "source": [
    "# === Bước 7: Lưu file processed ===\n",
    "print(\"\\n=== Bước 7: Lưu file processed ===\")\n",
    "\n",
    "OUTPUT_PATH = \"../../../processed/clean-data/TaipeiProcessed/28 March, 2025/calendar.csv\"\n",
    "save_file_processed(taipei_calendar_clean, OUTPUT_PATH)\n",
    "\n",
    "print(\"\\nHOÀN TẤT XỬ LÝ Taipei CALENDAR!\")"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "pythonai",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.5"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}