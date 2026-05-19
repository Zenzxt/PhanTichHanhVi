import pandas as pd
import random
from datetime import datetime, timedelta

# Danh sách sản phẩm cố định
products = [
    {"product_code":"cb350-hness-xamden", "product_name":  "CB350 H’ness", "vehicle_type": "Xe Côn Tay", "price":"129.990.000"},
    {"product_code":"cb350-hness-doden", "product_name":"CB350 H’ness" , "vehicle_type": "Xe Côn Tay" , "price":"129.990.000"},
    {"product_code":"cb500-tc-trangden", "product_name":"CB500 Hornet", "vehicle_type":"Xe Côn Tay", "price":"129.990.000"},
    {"product_code":"cb500-tc-doden", "product_name":"CB500 Hornet", "vehicle_type":"Xe Côn Tay", "price":"184.990.000"},
    {"product_code":"cb500-tc-den", "product_name":"CB500 Hornet", "vehicle_type":"Xe Côn Tay", "price":"184.990.000"},
    {"product_code":"cb650r-tc-xamdenbac", "product_name":"CB650R 2024", "vehicle_type":"Xe Côn Tay", "price":"256.990.000"},
    {"product_code":"cb1000-sp-den", "product_name":"CB1000 Hornet", "vehicle_type":"Xe Côn Tay", "price":"339.900.000"},
    {"product_code":"cb1000r-black-den", "product_name":"CB1000R 2023", "vehicle_type":"Xe Côn Tay", "price":"525.500.000"},
    {"product_code":"cb1000r-tc-doden", "product_name":"CB1000R 2023", "vehicle_type":"Xe Côn Tay", "price":"510.500.000"},
    {"product_code":"cb1000r-tc-xanhden", "product_name":"CB1000R 2023", "vehicle_type":"Xe Côn Tay", "price":"510.500.000"},
    {"product_code":"cbr150r-tt-do", "product_name":"CBR150R", "vehicle_type":"Xe Côn Tay", "price":"73.790.000"},
    {"product_code":"cbr150r-db-denxam", "product_name":"CBR150R", "vehicle_type":"Xe Côn Tay", "price":"73.290.000"},
    {"product_code":"cbr150r-tc-dendo", "product_name":"CBR150R", "vehicle_type":"Xe Côn Tay", "price":"72.290.000"},
    {"product_code":"cbr500r-tc-do", "product_name":"CBR500R 2024", "vehicle_type":"Xe Côn Tay", "price":"192.990.000"},
    {"product_code":"cbr500r-tc-den", "product_name":"CBR500R 2024", "vehicle_type":"Xe Côn Tay", "price":"192.990.000"},
    {"product_code":"cbr650r-tc-do", "product_name":"CBR650R 2024", "vehicle_type":"Xe Côn Tay", "price":"264.990.000"},
    {"product_code":"cbr650r-tc-den", "product_name":"CBR650R 2024", "vehicle_type":"Xe Côn Tay", "price":"264.990.000"},
    {"product_code":"cbr1000rr-sp-doxanhtrang", "product_name":"CBR1000RR-R Fireblade SP 2024", "vehicle_type":"Xe Côn Tay", "price":"1.051.000.000"},
    {"product_code":"goldwing-tc-bacden", "product_name":"Gold Wing 2024", "vehicle_type":"Xe Côn Tay", "price":"1.231.500.000"},
    {"product_code":"goldwing-tc-doden", "product_name":"Gold Wing 2024", "vehicle_type":"Xe Côn Tay", "price":"1.231.500.000"},
    {"product_code":"rebel500-tc-den", "product_name":"REBEL 500 2025", "vehicle_type":"Xe Côn Tay", "price":"181.300.000"},
    {"product_code":"rebel500-tc-trangden", "product_name":"REBEL 500 2025", "vehicle_type":"Xe Côn Tay", "price":"181.300.000"},
    {"product_code":"rebel500-tc-xamden", "product_name":"REBEL 500 2025", "vehicle_type":"Xe Côn Tay", "price":"181.300.000"},
    {"product_code":"rebel1100-dct-den", "product_name":"REBEL 1100 2023", "vehicle_type":"Xe Côn Tay", "price":"499.500.000"},
    {"product_code":"rebel1100-dct-xamden", "product_name":"REBEL 1100 2023", "vehicle_type":"Xe Côn Tay", "price":"499.500.000"},
    {"product_code":"rebel1100-tc-den", "product_name":"REBEL 1100 2023", "vehicle_type":"Xe Côn Tay", "price":"499.500.000"},
    {"product_code":"rebel1100-tc-xamden", "product_name":"REBEL 1100 2023", "vehicle_type":"Xe Côn Tay", "price":"499.500.000"},
    {"product_code":"winnerx-tt-dodentrang", "product_name":"WINNERX 2024", "vehicle_type":"Xe Côn Tay", "price":"50.560.000"},
    {"product_code":"winnerx-db-doden", "product_name":"WINNERX 2024", "vehicle_type":"Xe Côn Tay", "price":"50.060.000"},
    {"product_code":"winnerx-db-bacden", "product_name":"WINNERX 2024", "vehicle_type":"Xe Côn Tay", "price":"50.060.000"},
    {"product_code":"winnerx-db-den", "product_name":"WINNERX 2024", "vehicle_type":"Xe Côn Tay", "price":"50.060.000"},
    {"product_code":"winnerx-tc-doden", "product_name":"WINNERX 2024", "vehicle_type":"Xe Côn Tay", "price":"46.160.000"},
    {"product_code":"winnerx-tc-trangden", "product_name":"WINNERX 2024", "vehicle_type":"Xe Côn Tay", "price":"46.160.000"},
    {"product_code":"winnerx-tc-denbac", "product_name":"WINNERX 2024", "vehicle_type":"Xe Côn Tay", "price":"46.160.000"},
    {"product_code":"blade-tt-den", "product_name":"Blade", "vehicle_type":"Xe Số", "price":"21.943.637"},
    {"product_code":"blade-tt-dendo", "product_name":"Blade", "vehicle_type":"Xe Số", "price":"21.943.637"},
    {"product_code":"blade-tt-denxanh", "product_name":"Blade", "vehicle_type":"Xe Số", "price":"21.943.637"},
    {"product_code":"blade-db-den", "product_name":"Blade", "vehicle_type":"Xe Số", "price":"20.470.909"},
    {"product_code":"blade-tc-dendo", "product_name":"Blade", "vehicle_type":"Xe Số", "price":"18.900.000"},
    {"product_code":"blade-tc-denxanh", "product_name":"Blade", "vehicle_type":"Xe Số", "price":"18.900.000"},
    {"product_code":"cub-db-den", "product_name":"Super Cub C125", "vehicle_type":"Xe Số", "price":"87.273.818"},
    {"product_code":"cub-tc-xanhduong", "product_name":"Super Cub C125", "vehicle_type":"Xe Số", "price":"86.292.000"},
    {"product_code":"cub-tc-xanhxam", "product_name":"Super Cub C125", "vehicle_type":"Xe Số", "price":"86.292.000"},
    {"product_code": "future-db-xanhden", "product_name": "Future 125 FI", "vehicle_type": "Xe Số", "price": "32.193.818"},
    {"product_code": "future-db-denvang", "product_name": "Future 125 FI", "vehicle_type": "Xe Số", "price": "32.193.818"},
    {"product_code": "future-cc-xanhden", "product_name": "Future 125 FI", "vehicle_type": "Xe Số", "price": "31.702.909"},
    {"product_code": "future-cc-doden", "product_name": "Future 125 FI", "vehicle_type": "Xe Số", "price": "31.702.909"},
    {"product_code": "future-cc-trangden", "product_name": "Future 125 FI", "vehicle_type": "Xe Số", "price": "31.702.909"},
    {"product_code": "future-tc-xanhden", "product_name": "Future 125 FI", "vehicle_type": "Xe Số", "price": "30.524.727"},
    {"product_code": "wave110i-db-dennham", "product_name": "Wave Alpha 110", "vehicle_type": "Xe Số", "price": "18.742.909"},
    {"product_code": "wave110i-tc-trang", "product_name": "Wave Alpha 110", "vehicle_type": "Xe Số", "price": "17.859.273"},
    {"product_code": "wave110i-tc-xanh", "product_name": "Wave Alpha 110", "vehicle_type": "Xe Số", "price": "17.859.273"},
    {"product_code": "wave110i-tc-do", "product_name": "Wave Alpha 110", "vehicle_type": "Xe Số", "price": "17.859.273"},
    {"product_code": "wave-cd-xam", "product_name": "Wave Alpha phiên bản cổ điển", "vehicle_type": "Xe Số", "price": "18.939.273"},
    {"product_code": "wave-cd-xanh", "product_name": "Wave Alpha phiên bản cổ điển", "vehicle_type": "Xe Số", "price": "18.939.273"},
    {"product_code": "wave-cd-xamtrang", "product_name": "Wave Alpha phiên bản cổ điển", "vehicle_type": "Xe Số", "price": "18.939.273"},
    {"product_code": "waversx-tt-dodenbac", "product_name": "Wave RSX", "vehicle_type": "Xe Số", "price": "25.566.545"},
    {"product_code": "waversx-tt-trangdenbac", "product_name": "Wave RSX", "vehicle_type": "Xe Số", "price": "25.566.545"},
    {"product_code": "waversx-tt-xanhdenbac", "product_name": "Wave RSX", "vehicle_type": "Xe Số", "price": "25.566.545"},
    {"product_code": "waversx-db-denbac", "product_name": "Wave RSX", "vehicle_type": "Xe Số", "price": "23.602.909"},
    {"product_code": "waversx-tc-doden", "product_name": "Wave RSX", "vehicle_type": "Xe Số", "price": "18.900.000"},
    {"product_code": "waversx-tc-den", "product_name": "Wave RSX", "vehicle_type": "Xe Số", "price": "18.900.000"},
    {"product_code": "ab160i-tt-xamdoden", "product_name": "Air Blade 160/125", "vehicle_type": "Xe Số", "price": "58.390.000"},
    {"product_code": "ab160i-db-xanhdenvang", "product_name": "Air Blade 160/125", "vehicle_type": "Xe Tay Ga", "price": "57.890.000"},
    {"product_code": "ab160i-cc-bacxanhden", "product_name": "Air Blade 160/125", "vehicle_type": "Xe Tay Ga", "price": "57.190.000"},
    {"product_code": "ab160i-tc-denbac", "product_name": "Air Blade 160/125", "vehicle_type": "Xe Tay Ga", "price": "56.690.000"},
    {"product_code": "ab125i-tt-xamdoden", "product_name": "Air Blade 160/125", "vehicle_type": "Xe Tay Ga", "price": "43.681.091"},
    {"product_code": "ab125i-db-denvang", "product_name": "Air Blade 160/125", "vehicle_type": "Xe Tay Ga", "price": "43.190.182"},
    {"product_code": "ab125i-cc-bacxanhden", "product_name": "Air Blade 160/125", "vehicle_type": "Xe Tay Ga", "price": "42.502.909"},
    {"product_code": "ab125i-cc-bacdoden", "product_name": "Air Blade 160/125", "vehicle_type": "Xe Tay Ga", "price": "42.502.909"},
    {"product_code": "ab125i-tc-denbac", "product_name": "Air Blade 160/125", "vehicle_type": "Xe Tay Ga", "price": "42.012.000"},
    {"product_code": "ab125i-tc-dodenbac", "product_name": "Air Blade 160/125", "vehicle_type": "Xe Tay Ga", "price": "42.012.000"},
    {"product_code": "lead-db-xanhden", "product_name": "LEAD ABS", "vehicle_type": "Xe Tay Ga", "price": "45.644.727"},
    {"product_code": "lead-db-denmo", "product_name": "LEAD ABS", "vehicle_type": "Xe Tay Ga", "price": "45.644.727"},
    {"product_code": "lead-cc-xanh", "product_name": "LEAD ABS", "vehicle_type": "Xe Tay Ga", "price": "41.717.455"},
    {"product_code": "lead-cc-do", "product_name": "LEAD ABS", "vehicle_type": "Xe Tay Ga", "price": "41.717.455"},
    {"product_code": "lead-tc-trang", "product_name": "LEAD ABS", "vehicle_type": "Xe Tay Ga", "price": "39.557.455"},
    {"product_code": "sh160i-tt-xamden", "product_name": "SH160i/125i", "vehicle_type": "Xe Tay Ga", "price": "102.190.000"},
    {"product_code": "sh160i-db-den", "product_name": "SH160i/125i", "vehicle_type": "Xe Tay Ga", "price": "101.690.000"},
    {"product_code": "sh160i-cc-trangden", "product_name": "SH160i/125i", "vehicle_type": "Xe Tay Ga", "price": "100.490.000"},
    {"product_code": "sh160i-cc-doden", "product_name": "SH160i/125i", "vehicle_type": "Xe Tay Ga", "price": "100.490.000"},
    {"product_code": "sh160i-tc-doden", "product_name": "SH160i/125i", "vehicle_type": "Xe Tay Ga", "price": "92.490.000"},
    {"product_code": "sh160i-tc-trangden", "product_name": "SH160i/125i", "vehicle_type": "Xe Tay Ga", "price": "92.490.000"},
    {"product_code": "sh160i-tc-den", "product_name": "SH160i/125i", "vehicle_type": "Xe Tay Ga", "price": "92.490.000"},
    {"product_code": "sh125i-tt-xamden", "product_name": "SH160i/125i", "vehicle_type": "Xe Tay Ga", "price": "83.444.727"},
    {"product_code": "sh125i-db-den", "product_name": "SH160i/125i", "vehicle_type": "Xe Tay Ga", "price": "82.953.818"},
    {"product_code": "sh125i-cc-trangden", "product_name": "SH160i/125i", "vehicle_type": "Xe Tay Ga", "price": "81.775.637"},
    {"product_code": "sh125i-cc-doden", "product_name": "SH160i/125i", "vehicle_type": "Xe Tay Ga", "price": "81.775.637"},
    {"product_code": "sh125i-tc-den", "product_name": "SH160i/125i", "vehicle_type": "Xe Tay Ga", "price": "73.921.091"},
    {"product_code": "sh125i-tc-doden", "product_name": "SH160i/125i", "vehicle_type": "Xe Tay Ga", "price": "73.921.091"},
    {"product_code": "sh125i-tc-trangden", "product_name": "SH160i/125i", "vehicle_type": "Xe Tay Ga", "price": "73.921.091"},
    {"product_code": "sh350i-tt-xanhladen", "product_name": "SH350i", "vehicle_type": "Xe Tay Ga", "price": "152.690.000"},
    {"product_code": "sh350i-tt-xamden", "product_name": "SH350i", "vehicle_type": "Xe Tay Ga", "price": "152.690.000"},
    {"product_code": "sh350i-db-xamden", "product_name": "SH350i", "vehicle_type": "Xe Tay Ga", "price": "152.190.000"},
    {"product_code": "sh350i-cc-trangden", "product_name": "SH350i", "vehicle_type": "Xe Tay Ga", "price": "151.190.000"},
    {"product_code": "shmode-tt-xamden", "product_name": "SH Mode 125", "vehicle_type": "Xe Tay Ga", "price": "63.808.363"},
    {"product_code": "shmode-db-bacden", "product_name": "SH Mode 125", "vehicle_type": "Xe Tay Ga", "price": "63.317.455"},
    {"product_code": "shmode-cc-doden", "product_name": "SH Mode 125", "vehicle_type": "Xe Tay Ga", "price": "62.139.273"},
    {"product_code": "shmode-cc-xanhden", "product_name": "SH Mode 125", "vehicle_type": "Xe Tay Ga", "price": "62.139.273"},
    {"product_code": "shmode-tc-do", "product_name": "SH Mode 125", "vehicle_type": "Xe Tay Ga", "price": "57.132.000"},
    {"product_code": "shmode-tc-trang", "product_name": "SH Mode 125", "vehicle_type": "Xe Tay Ga", "price": "57.132.000"},
    {"product_code": "shmode-tc-xanh", "product_name": "SH Mode 125", "vehicle_type": "Xe Tay Ga", "price": "57.132.000"},
    {"product_code": "vario125i-tt-xanhden", "product_name": "VARIO 125", "vehicle_type": "Xe Tay Ga", "price": "41.226.545"},
    {"product_code": "vario125i-db-doden", "product_name": "VARIO 125", "vehicle_type": "Xe Tay Ga", "price": "40.735.637"},
    {"product_code": "vario125i-db-den", "product_name": "VARIO 125", "vehicle_type": "Xe Tay Ga", "price": "40.735.637"},
    {"product_code": "vario160i-tt-xamdenbac", "product_name": "VARIO 160", "vehicle_type": "Xe Tay Ga", "price": "56.490.000"},
    {"product_code": "vario160i-db-dodenbac", "product_name": "VARIO 160", "vehicle_type": "Xe Tay Ga", "price": "55.990.000"},
    {"product_code": "vario160i-cc-xanhdenbac", "product_name": "VARIO 160", "vehicle_type": "Xe Tay Ga", "price": "52.490.000"},
    {"product_code": "vario160i-tc-denbac", "product_name": "VARIO 160", "vehicle_type": "Xe Tay Ga", "price": "51.990.000"},
    {"product_code": "vision-tt-xamden", "product_name": "VISION", "vehicle_type": "Xe Tay Ga", "price": "36.612.000"},
    {"product_code": "vision-tt-den", "product_name": "VISION", "vehicle_type": "Xe Tay Ga", "price": "36.612.000"},
    {"product_code": "vision-cd-vangdenbac", "product_name": "VISION", "vehicle_type": "Xe Tay Ga", "price": "36.612.000"},
    {"product_code": "vision-cd-xanhdenbac", "product_name": "VISION", "vehicle_type": "Xe Tay Ga", "price": "36.612.000"},
    {"product_code": "vision-db-nauden", "product_name": "VISION", "vehicle_type": "Xe Tay Ga", "price": "34.353.818"},
    {"product_code": "vision-cc-doden", "product_name": "VISION", "vehicle_type": "Xe Tay Ga", "price": "32.979.273"},
    {"product_code": "vision-cc-xanhden", "product_name": "VISION", "vehicle_type": "Xe Tay Ga", "price": "32.979.273"},
    {"product_code": "vision-tc-trangden", "product_name": "VISION", "vehicle_type": "Xe Tay Ga", "price": "31.310.182"},
]

# Tiếp tục từ đoạn trước
start_date = datetime(2024, 1, 1)
end_date = datetime(2024, 12, 31)
date_range = pd.date_range(start=start_date, end=end_date)

# Xác định mùa từ tháng
def get_season(date):
    month = date.month
    if month in [3, 4, 5]:
        return "Xuân"
    elif month in [6, 7, 8]:
        return "Hạ"
    elif month in [9, 10, 11]:
        return "Thu"
    else:
        return "Đông"

# Tạo dataset lượt xem
data = []

for date in date_range:
    season = get_season(date)
    for p in products:
        vehicle_type = p["vehicle_type"]
        # Thiết lập lượng xem trung bình theo loại xe
        if "CBR1000RR" in p["product_name"] or "REBEL 500" in p["product_name"] or "CBR150R" in p["product_name"] or "CBR650R" in p["product_name"] or "CBR500R" in p["product_name"]:
            base_views = random.randint(80, 150)
        elif vehicle_type == "Xe Tay Ga":
            base_views = random.randint(50, 100)
        elif vehicle_type == "Xe Côn Tay":
            base_views = random.randint(30, 60)
        else:  # Xe Số
            base_views = random.randint(10, 30)

        # Thêm biến động ngẫu nhiên theo mùa (ví dụ xuân xem nhiều hơn)
        if season == "Xuân":
            views = int(base_views * random.uniform(1.1, 1.4))
        elif season == "Hạ":
            views = int(base_views * random.uniform(0.9, 1.1))
        elif season == "Thu":
            views = int(base_views * random.uniform(0.95, 1.2))
        else:  # Đông
            views = int(base_views * random.uniform(0.8, 1.1))

        data.append({
            "product_code": p["product_code"],
            "product_name": p["product_name"],
            "vehicle_type": p["vehicle_type"],
            "price": p["price"],
            "date": date.strftime("%Y-%m-%d"),
            "season": season,
            "views": views
        })

# Xuất thành DataFrame
df = pd.DataFrame(data)

# Lưu ra file CSV
df.to_csv("motorcycle_user_behavior_2024.csv", index=False, encoding="utf-8-sig")
print("✅ Dữ liệu hành vi đã được tạo và lưu vào file.")
