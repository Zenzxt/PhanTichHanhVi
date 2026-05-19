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

accessories = [
    {"product_code": "muhiway", "product_name": "Mũ Hiway Tiêu Chuẩn", "vehicle_type": "Phụ Kiện", "price": "136.473"},
    {"product_code": "mujetthoitrang", "product_name": "Mũ Jet Thời Trang", "vehicle_type": "Phụ Kiện", "price": "313.200"},
    {"product_code": "mujetcd", "product_name": "Mũ Jet Cổ Điển", "vehicle_type": "Phụ Kiện", "price": "411.382"},
    {"product_code": "munex30", "product_name": "Mũ cả đầu không cằm Nex 30", "vehicle_type": "Phụ Kiện", "price": "669.000"},
    {"product_code": "munex70", "product_name": "Mũ cả đầu Nex 70", "vehicle_type": "Phụ Kiện", "price": "1.099.000"},
    {"product_code": "moctreochiakho", "product_name": "Móc treo chìa khóa", "vehicle_type": "Phụ Kiện", "price": "11.782"},
    {"product_code": "opsmartkey3nut", "product_name": "Ốp chìa khóa Smartkey 3 nút", "vehicle_type": "Phụ Kiện", "price": "36.327"},
    {"product_code": "opsmartkey2nut", "product_name": "Ốp chìa khóa Smartkey 2 nút", "vehicle_type": "Phụ Kiện", "price": "36.327"},
    {"product_code": "opchanbuntruoc", "product_name": "Ốps chắn bùn trước", "vehicle_type": "Phụ Kiện", "price": "44.182"},
    {"product_code": "opchanbunsauwinnerx", "product_name": "[WINNER X] Ốp chắn bùn sau", "vehicle_type": "Phụ Kiện", "price": "44.182"},
    {"product_code": "opchanbunsauvision", "product_name": "[VISION] Ốp chắn bùn sau", "vehicle_type": "Phụ Kiện", "price": "68.727"},
    {"product_code": "opchanbunsaushmode", "product_name": "[SH Mode 125] Ốp chắn bùn sau", "vehicle_type": "Phụ Kiện", "price": "57.927"},
    {"product_code": "opchanbuntruoclead", "product_name": "[LEAD ABS] Ốp chắn bùn trước", "vehicle_type": "Phụ Kiện", "price": "49.091"},
    {"product_code": "opchanbuntruocsh160i", "product_name": "[SH160i/125i] Ốp chắn bùn trước", "vehicle_type": "Phụ Kiện", "price": "63.818"},
    {"product_code": "opchanbuntruocshmode", "product_name": "[SH Mode 125] Ốp chắn bùn trước", "vehicle_type": "Phụ Kiện", "price": "57.819"},
    {"product_code": "opchanbuntruocvision", "product_name": "[VISION] Ốp chắn bùn trước", "vehicle_type": "Phụ Kiện", "price": "68.727"},
    {"product_code": "opchanbuntruocwinnerx", "product_name": "[WINNER X] Ốp chắn bùn trước", "vehicle_type": "Phụ Kiện", "price": "44.182"},
    {"product_code": "opchanbunsaush160i", "product_name": "[SH160i/125i] Ốp chắn bùn sau", "vehicle_type": "Phụ Kiện", "price": "63.818"},
    {"product_code": "opchanbunsaulead", "product_name": "[LEAD ABS] Ốp chắn bùn sau", "vehicle_type": "Phụ Kiện", "price": "54.000"},
    {"product_code": "chanbuntrongwinnerx", "product_name": "[WINNER X] Ốp chắn bùn trong", "vehicle_type": "Phụ Kiện", "price": "93.273"},
    {"product_code": "boopchanbuntruocsuperclub", "product_name": "[Super Cub C125] Bộ ốp chắn bùn trước", "vehicle_type": "Phụ Kiện", "price": "325.000"},
    {"product_code": "opchanbunsau", "product_name": "Ốp chắn bùn sau", "vehicle_type": "Phụ Kiện", "price": "58.909" },
    {"product_code": "opbaulocgio", "product_name": "Ốp bầu lọc gió", "vehicle_type": "Phụ Kiện", "price": "162.000" },
    {"product_code": "opbaulocgiolead", "product_name": "[LEAD ABS] Ốp bầu lọc gió", "vehicle_type": "Phụ Kiện", "price": "137.455" },
    {"product_code": "opbaulocgiosh160i", "product_name": "[SH160i/125i] Ốp bầu lọc gió", "vehicle_type": "Phụ Kiện", "price": "215.018" },
    {"product_code": "opbaulocgiosh350i", "product_name": "[SH350i] Ốp bầu lọc gió", "vehicle_type": "Phụ Kiện", "price": "314.182" },
    {"product_code": "opbaulocgioshmode", "product_name": "[SH Mode 125] Ốp bầu lọc gió", "vehicle_type": "Phụ Kiện", "price": "171.818" },
    {"product_code": "opbaulocgiovario160", "product_name": "[VARIO 160] Ốp bầu lọc gió", "vehicle_type": "Phụ Kiện", "price": "162.000" },
    {"product_code": "opbaulocgiovision", "product_name": "[VISION] Ốp bầu lọc gió", "vehicle_type": "Phụ Kiện", "price": "191.455" },
    {"product_code": "opbolead", "product_name": "[LEAD ABS] Ốp pô", "vehicle_type": "Phụ Kiện", "price": "162.000" },
    {"product_code": "oppo", "product_name": "Ốp pô", "vehicle_type": "Phụ Kiện", "price": "186.545" },
    {"product_code": "opposh160i", "product_name": "[SH160i/125i] Ốp pô", "vehicle_type": "Phụ Kiện", "price": "234.655" },
    {"product_code": "opposh350i", "product_name": "[SH350i] Ốp pô", "vehicle_type": "Phụ Kiện", "price": "309.273" },
    {"product_code": "opposhmode", "product_name": "[SH Mode 125] Ốp pô", "vehicle_type": "Phụ Kiện", "price": "205.200" },
    {"product_code": "oppovario160", "product_name": "[VARIO 160] Ốp pô", "vehicle_type": "Phụ Kiện", "price": "171.818" },
    {"product_code": "oppovision", "product_name": "[VISION] Ốp pô", "vehicle_type": "Phụ Kiện", "price": "171.818" },
    {"product_code": "oppowinnerx", "product_name": "[WINNER X] Ốp pô", "vehicle_type": "Phụ Kiện", "price": "162.000" },
    {"product_code": "opduoipovario160", "product_name": "[VARIO 160] Ốp đuôi pô", "vehicle_type": "Phụ Kiện", "price": "103.091" },
    {"product_code": "opduoipowinnerx", "product_name": "[WINNER X] Ốp đuôi pô", "vehicle_type": "Phụ Kiện", "price": "117.818" },
    {"product_code": "opdensoibiensosh160i", "product_name": "[SH160i/125i] Ốp đèn soi biển số", "vehicle_type": "Phụ Kiện", "price": "126.655" },
    {"product_code": "opdensoibiensoshmode", "product_name": "[SH Mode 125] Ốp đèn soi biển số", "vehicle_type": "Phụ Kiện", "price": "126.655" },
    {"product_code": "opdensoibiensovision", "product_name": "[VISION] Ốp đèn soi biển số", "vehicle_type": "Phụ Kiện", "price": "127.637"},
    {"product_code": "opdongcotraiphai", "product_name": "Ốp động cơ trái phải", "vehicle_type": "Phụ Kiện", "price": "5.547.000"},
    {"product_code": "opgacchansau", "product_name": "Ốp gác chân sau", "vehicle_type": "Phụ Kiện", "price": "93.273"},
    {"product_code": "opgacchansaush160i", "product_name": "[SH160i/125i] Ốp gác chân sau", "vehicle_type": "Phụ Kiện", "price": "132.534"},
    {"product_code": "opgacchansaushmode", "product_name": "[SH Mode 125] Ốp gác chân sau", "vehicle_type": "Phụ Kiện", "price": "137.455"},
    {"product_code": "boopgacchansautaiphailead", "product_name": "[LEAD ABS] Bộ ốp gác chân sau trái phải", "vehicle_type": "Phụ Kiện", "price": "88.363"},
    {"product_code": "opketnuoc", "product_name": "Ốp két nước", "vehicle_type": "Phụ Kiện", "price": "78.545"},
    {"product_code": "opketannhietlead", "product_name": "[LEAD ABS] Ốp két tản nhiệt", "vehicle_type": "Phụ Kiện", "price": "157.091"},
    {"product_code": "opkettannhiet", "product_name": "Ốp két tản nhiệt", "vehicle_type": "Phụ Kiện", "price": "152.182"},
    {"product_code": "opkettannhiet2", "product_name": "Ốp két tản nhiệt", "vehicle_type": "Phụ Kiện", "price": "1.967.000"},
    {"product_code": "opkettannhietsh160i", "product_name": "[SH160i/125i] Ốp két tản nhiệt", "vehicle_type": "Phụ Kiện", "price": "185.563"},
    {"product_code": "opkettannhietshmode", "product_name": "[SH Mode 125] Ốp két tản nhiệt", "vehicle_type": "Phụ Kiện", "price": "166.909"},
    {"product_code": "opkettannhietvario", "product_name": "[VARIO 160] Ốp két tản nhiệt", "vehicle_type": "Phụ Kiện", "price": "166.909"},
    {"product_code": "opmatnatruoc", "product_name": "Ốp mặt nạ trước", "vehicle_type": "Phụ Kiện", "price": "166.909"},
    {"product_code": "opmatnatruoclead", "product_name": "[LEAD ABS] Ốp mặt nạ trước", "vehicle_type": "Phụ Kiện", "price": "152.182"},
    {"product_code": "opmatnatruocsh160i", "product_name": "[SH160i/125i] Ốp mặt nạ trước", "vehicle_type": "Phụ Kiện", "price": "260.182"},
    {"product_code": "opmatnatruocvision", "product_name": "[VISION] Ốp mặt nạ trước", "vehicle_type": "Phụ Kiện", "price": "250.363"},
    {"product_code": "opmatnatruocwinnerx", "product_name": "[WINNER X] Ốp mặt nạ trước", "vehicle_type": "Phụ Kiện", "price": "147.273"},
    {"product_code": "matnatruocsh350i", "product_name": "[SH350i] Mặt nạ trước", "vehicle_type": "Phụ Kiện", "price": "495.818"},
    {"product_code": "optaydatsaush160i", "product_name": "[SH160i/125i] Ốp tay dắt sau", "vehicle_type": "Phụ Kiện", "price": "270.000"},
    {"product_code": "optaydatsaushmode", "product_name": "[SH Mode 125] Ốp tay dắt sau", "vehicle_type": "Phụ Kiện", "price": "264.109"},
    {"product_code": "optaydatsauvario160", "product_name": "[VARIO 160] Ốp tay dắt sau", "vehicle_type": "Phụ Kiện", "price": "186.545"},
    {"product_code": "optaydatsauvision", "product_name": "[VISION] Ốp tay dắt sau", "vehicle_type": "Phụ Kiện", "price": "250.363"},
    { "product_code": "tamchangamxe", "product_name": "Tấm chắn gầm xe", "vehicle_type": "Phụ Kiện", "price": "7.644.000" },
    { "product_code": "opnapbinhxanglead", "product_name": "[LEAD ABS] Ốp nắp bình xăng", "vehicle_type": "Phụ Kiện", "price": "73.637" },
    { "product_code": "tamdanbinhxang", "product_name": "Tấm dán bình xăng", "vehicle_type": "Phụ Kiện", "price": "370.000" },
    { "product_code": "tamdancanhbinhxang", "product_name": "Tấm dán cạnh bình xăng", "vehicle_type": "Phụ Kiện", "price": "406.000" },
    { "product_code": "tamdangiuabinhxang", "product_name": "Tấm dán giữa bình xăng", "vehicle_type": "Phụ Kiện", "price": "219.000" },
    { "product_code": "tamdannapbinhxang", "product_name": "Tấm dán nắp bình xăng", "vehicle_type": "Phụ Kiện", "price": "142.000" },
    { "product_code": "tamdanthanbinhxang", "product_name": "Tấm dán thân bình xăng", "vehicle_type": "Phụ Kiện", "price": "575.000" },
    { "product_code": "temvanh", "product_name": "Tem vành", "vehicle_type": "Phụ Kiện", "price": "834.000" },
    { "product_code": "temdam84hondabike", "product_name": "Tem dán 84HondaBikers", "vehicle_type": "Phụ Kiện", "price": "79.000" },
    { "product_code": "opthanxetraiphaiwinnerx", "product_name": "[WINNER X] Ốp thân xe trái phải", "vehicle_type": "Phụ Kiện", "price": "235.637" },
    { "product_code": "botemtrangtribacden", "product_name": "Bộ tem trang trí bạc đen", "vehicle_type": "Phụ Kiện", "price": "237.600" },
    { "product_code": "botemtrangtricam", "product_name": "Bộ tem trang trí - Cam", "vehicle_type": "Phụ Kiện", "price": "270.000" },
    { "product_code": "botemtrangtricamvision", "product_name": "[VISION] Bộ tem trang trí - Cam", "vehicle_type": "Phụ Kiện", "price": "237.600" },
    { "product_code": "botemtrangtrido", "product_name": "Bộ tem trang trí - Đỏ", "vehicle_type": "Phụ Kiện", "price": "270.000" },
    { "product_code": "botemtrangtridobac", "product_name": "Bộ tem trang trí - Đỏ bạc", "vehicle_type": "Phụ Kiện", "price": "237.600" },
    { "product_code": "botemtrangtridovision", "product_name": "[VISION] Bộ tem trang trí - Đỏ", "vehicle_type": "Phụ Kiện", "price": "237.600" },
    { "product_code": "botemtrangtrinau", "product_name": "Bộ tem trang trí - Nâu", "vehicle_type": "Phụ Kiện", "price": "270.000" },
    { "product_code": "botemtrangtrish160i", "product_name": "[SH160i/125i] Bộ tem trang trí", "vehicle_type": "Phụ Kiện", "price": "322.920" },
    { "product_code": "botemtrangtrixam", "product_name": "Bộ tem trang trí - Xám", "vehicle_type": "Phụ Kiện", "price": "270.000" },
    { "product_code": "botemtrangtrixamcam", "product_name": "Bộ tem trang trí - Xám cam", "vehicle_type": "Phụ Kiện", "price": "237.600" },
    { "product_code": "botemtrangtrixanh", "product_name": "Bộ tem trang trí - Xanh", "vehicle_type": "Phụ Kiện", "price": "270.000" },
    { "product_code": "botemtrangtrixanhvision", "product_name": "[VISION] Bộ tem trang trí - Xanh", "vehicle_type": "Phụ Kiện", "price": "237.600" },
    { "product_code": "opmatdonghowinnerx", "product_name": "[WINNER X] Ốp mặt đông hồ", "vehicle_type": "Phụ Kiện", "price": "981.82" },
    { "product_code": "changiomatdongho", "product_name": "Chắn gió mặt đồng hồ", "vehicle_type": "Phụ Kiện", "price": "122.727" },
    { "product_code": "changiomatdonghoabsvario160", "product_name": "[VARIO 160] Chắn gió mặt đồng hồ ABS", "vehicle_type": "Phụ Kiện", "price": "112.909" },
    { "product_code": "changiomatdonghocbsvario160", "product_name": "[VARIO 160] Chắn gió mặt đồng hồ CBS", "vehicle_type": "Phụ Kiện", "price": "112.909" },
    { "product_code": "changiomatdonghosh160i", "product_name": "[SH160i/125i] Chắn gió mặt đồng hồ", "vehicle_type": "Phụ Kiện", "price": "142.363" },
    { "product_code": "changiomatdonghovision", "product_name": "[VISION] Chắn gió mặt đồng hồ", "vehicle_type": "Phụ Kiện", "price": "162.000" },
    {"product_code": "gacbaga", "product_name": "Gác baga", "vehicle_type": "Phụ Kiện", "price": "180.000"},
    {"product_code": "gacdechansau", "product_name": "Gác để chân sau", "vehicle_type": "Phụ Kiện", "price": "1.369.000"},
    {"product_code": "giachohangsausupercub", "product_name": "[Super Cub C125] Giá chở hàng sau", "vehicle_type": "Phụ Kiện", "price": "1.470.000"},
    {"product_code": "giadechanchinh", "product_name": "Giá để chân (chính)", "vehicle_type": "Phụ Kiện", "price": "1.599.000"},
    {"product_code": "dechanchongcanh", "product_name": "Đế chân chống cạnh", "vehicle_type": "Phụ Kiện", "price": "839.000"},
    {"product_code": "hopdungdienthoaiwinnerx", "product_name": "[WINNER X] Hộp đựng điện thoại", "vehicle_type": "Phụ Kiện", "price": "235.637"},
    {"product_code": "napchupdauphanh", "product_name": "Nắp chụp dầu phanh", "vehicle_type": "Phụ Kiện", "price": "513.000"},
    {"product_code": "opchupdauphanhsau", "product_name": "Ốp chụp dầu phanh", "vehicle_type": "Phụ Kiện", "price": "513.000"},
    {"product_code": "napdayvanlop", "product_name": "Nắp đậy van lốp", "vehicle_type": "Phụ Kiện", "price": "144.000"},
    {"product_code": "thamlotchan", "product_name": "Thảm lót chân", "vehicle_type": "Phụ Kiện", "price": "260.182"},
    {"product_code": "thamlotchanlead", "product_name": "[LEAD ABS] Thảm lót chân", "vehicle_type": "Phụ Kiện", "price": "260.182"},
    {"product_code": "thamlotchansh160i125i", "product_name": "[SH160i/125i] Thảm lót chân", "vehicle_type": "Phụ Kiện", "price": "348.545"},
    {"product_code": "thamlotchansh350i", "product_name": "[SH350i] Thảm lót chân", "vehicle_type": "Phụ Kiện", "price": "412.363"},
    {"product_code": "thamlotchanshmode125", "product_name": "[SH Mode 125] Thảm lót chân", "vehicle_type": "Phụ Kiện", "price": "126.655"},
    {"product_code": "thamlotchanvario125", "product_name": "[VARIO 125] Thảm lót chân", "vehicle_type": "Phụ Kiện", "price": "116.837"},
    {"product_code": "thamlotchanvario160", "product_name": "[VARIO 160] Thảm lót chân", "vehicle_type": "Phụ Kiện", "price": "270.000"},
    {"product_code": "thamlotchanvision", "product_name": "[VISION] Thảm lót chân", "vehicle_type": "Phụ Kiện", "price": "126.655"},
    {"product_code": "thamlotchanvision1", "product_name": "[VISION] Thảm lót chân", "vehicle_type": "Phụ Kiện", "price": "303.382"},
    {"product_code": "tayphanh", "product_name": "Tay phanh", "vehicle_type": "Phụ Kiện", "price": "5.640.000"},
    {"product_code": "quathamdau", "product_name": "Que thăm dầu", "vehicle_type": "Phụ Kiện", "price": "649.000"},
    {"product_code": "matnadentruoc", "product_name": "Mặt nạ đèn trước", "vehicle_type": "Phụ Kiện", "price": "1.585.000"},
    {"product_code": "kepcaitaylai", "product_name": "Kẹt cài tay lái", "vehicle_type": "Phụ Kiện", "price": "1.112.000"},
    {"product_code": "baovedongco", "product_name": "Bảo vệ động cơ", "vehicle_type": "Phụ Kiện", "price": "11.372.000"},
    {"product_code": "gacdechansau2", "product_name": "Gác để chân sau", "vehicle_type": "Phụ Kiện", "price": "17.198.000"},
    {"product_code": "chanchongsau", "product_name": "Chân chống sau", "vehicle_type": "Phụ Kiện", "price": "2.369.000"},
    {"product_code": "baovetaylai", "product_name": "Bảo vệ tay lái", "vehicle_type": "Phụ Kiện", "price": "3.822.000"},
    {"product_code": "opbaovegamxe", "product_name": "Ốp bảo vệ gầm xe", "vehicle_type": "Phụ Kiện", "price": "3.868.000"},
    {"product_code": "bokithayenxe", "product_name": "Bộ kit hạ yên xe", "vehicle_type": "Phụ Kiện", "price": "4.490.000"},
    {"product_code": "tamlogio", "product_name": "Tấm lọc gió", "vehicle_type": "Phụ Tùng", "price": "51.000"},
    {"product_code": "bugi", "product_name": "Bugi", "vehicle_type": "Phụ Tùng", "price": "40.000"},
    {"product_code": "bomaphanh", "product_name": "Bộ má phanh", "vehicle_type": "Phụ Tùng", "price": "61.000"},
    {"product_code": "bomaphanhdau", "product_name": "Bộ má phanh dầu", "vehicle_type": "Phụ Tùng", "price": "113.000"},
    {"product_code": "bonhongxich", "product_name": "Bộ nhông xích", "vehicle_type": "Phụ Tùng", "price": "175.000"},
    {"product_code": "acquy", "product_name": "Ác quy", "vehicle_type": "Phụ Tùng", "price": "239.000"},
    {"product_code": "lopsau", "product_name": "Lớp sau", "vehicle_type": "Phụ Tùng", "price": "228.000"},
    {"product_code": "loptruoc", "product_name": "Lớp trước", "vehicle_type": "Phụ Tùng", "price": "191.000"},
    {"product_code": "dautonghop4tsl10w30mapro", "product_name": "Dầu Tổng hợp Cao cấp 4T SL 10W-30 MA Pro Honda", "vehicle_type": "Dầu Nhớt", "price": "309.000" },
    {"product_code": "daunhonxeso4tsl10w30mapro", "product_name": "Dầu nhờn xe số 4T SL 10W-30 MA Pro Honda", "vehicle_type": "Dầu Nhớt", "price": "84.000" },
    {"product_code": "daunhonxega4tsl10w30mbpro", "product_name": "Dầu nhờn xe ga 4T SL 10W-30 MB Pro Honda", "vehicle_type": "Dầu Nhớt", "price": "89.000" },
    {"product_code": "daunhonxeso4tsl10w30mapro200l", "product_name": "Dầu nhờn xe số 4T SL 10W-30 MA Pro Honda (200L)", "vehicle_type": "Dầu Nhớt", "price": "91.210" },
    {"product_code": "daunhonxega4tsl10w30mbpro200l", "product_name": "Dầu nhờn xe ga 4T SL 10W-30 MB Pro Honda (200L)", "vehicle_type": "Dầu Nhớt", "price": "108.050" },
    {"product_code": "daulamsachboitronxich", "product_name": "Dầu làm sạch và bôi trơn xích (sên) tải Honda", "vehicle_type": "Dầu Nhớt", "price": "199.000" },
    {"product_code": "nuoclammat", "product_name": "Nước làm mát", "vehicle_type": "Dầu Nhớt", "price": "38.000" },
    {"product_code": "dungdichvesinhkimphun", "product_name": "Dung dịch vệ sinh kim phun và buồng đốt xe máy", "vehicle_type": "Dầu Nhớt", "price": "52.000" },
    {"product_code": "daugiamxoc", "product_name": "Dầu giảm sốc", "vehicle_type": "Dầu Nhớt", "price": "35.000" },
    {"product_code": "dauhopso", "product_name": "Dầu hộp số", "vehicle_type": "Dầu Nhớt", "price": "36.000" },
    {"product_code": "dauphanh", "product_name": "Dầu phanh", "vehicle_type": "Dầu Nhớt", "price": "50.000" }
]

start_date = datetime(2024, 1, 1)
end_date = datetime(2024, 12, 31)
date_range = pd.date_range(start=start_date, end=end_date)

# Hàm xác định mùa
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

# Định nghĩa nhóm xe theo danh sách bạn cung cấp
xe_tay_ga_list = [
    "SH350i","SH160i/125i","SH Mode 125","VARIO 160","Air Blade 160/125",
    "VARIO 125","LEAD ABS","VISION"
]

xe_so_list = [
    "Super Cub C125", "Future 125 FI", "Wave Alpha phiên bản cổ điển",
    "Wave RSX", "Blade", "Wave Alpha 110"
]

xe_con_tay_bigbike_list = [
    "CBR1000RR", "CB350 H'ness", "CB500 Hornet", "CB650R", "CB1000", "CB1000R", "CBR150R",
    "CBR500R", "CBR650R", "REBEL 500", "REBEL 1100", "Gold Wing", "WINNER X 2024"
]

data = []
order_count = 0

def get_combo_accessories(product_name):
                combos = {
                    "SH350i": [
                        {"product_code": "opposh350i", "quantity": 1, "prob": 0.5},
                        {"product_code": "opbaulocgiosh350i", "quantity": 1, "prob": 0.4},
                        {"product_code": "matnatruocsh350i", "quantity": 1, "prob": 0.4},
                        {"product_code": "thamlotchansh350i", "quantity": 1, "prob": 0.6},                  
                    ],
                    "VARIO 125": [
                        {"product_code": "thamlotchanvario125", "quantity": 1, "prob": 0.6},
                    ],
                    "VISION": [
                        {"product_code": "opchanbunsauvision", "quantity": 1, "prob": 0.5},
                        {"product_code": "opchanbuntruocvision", "quantity": 1, "prob": 0.4},
                        {"product_code": "opbaulocgiovision", "quantity": 1, "prob": 0.4},
                        {"product_code": "oppovision", "quantity": 1, "prob": 0.4},
                        {"product_code": "opdensoibiensovision", "quantity": 1, "prob": 0.4},
                        {"product_code": "opmatnatruocvision", "quantity": 1, "prob": 0.4},
                        {"product_code": "optaydatsauvision", "quantity": 1, "prob": 0.4},
                        {"product_code": "botemtrangtricamvision", "quantity": 1, "prob": 0.2},
                        {"product_code": "botemtrangtridovision", "quantity": 1, "prob": 0.2},
                        {"product_code": "botemtrangtrixanhvision", "quantity": 1, "prob": 0.2},
                        {"product_code": "changiomatdonghovision", "quantity": 1, "prob": 0.4},
                        {"product_code": "thamlotchanvision", "quantity": 1, "prob": 0.6},
                        {"product_code": "thamlotchanvision1", "quantity": 1, "prob": 0.6},
                    ],
                    "SH160i/125i": [
                        {"product_code": "opchanbuntruocsh160i", "quantity": 1, "prob": 0.5},
                        {"product_code": "opchanbunsaush160i", "quantity": 1, "prob": 0.4},
                        {"product_code": "opbaulocgiosh160i", "quantity": 1, "prob": 0.4},
                        {"product_code": "opposh160i", "quantity": 1, "prob": 0.4},
                        {"product_code": "opdensoibiensosh160i", "quantity": 1, "prob": 0.4},
                        {"product_code": "opgacchansaush160i", "quantity": 1, "prob": 0.4},
                        {"product_code": "opkettannhietsh160i", "quantity": 1, "prob": 0.4},
                        {"product_code": "opmatnatruocsh160i", "quantity": 1, "prob": 0.4},
                        {"product_code": "optaydatsaush160i", "quantity": 1, "prob": 0.4},
                        {"product_code": "botemtrangtrish160i", "quantity": 1, "prob": 0.2},
                        {"product_code": "changiomatdonghosh160i", "quantity": 1, "prob": 0.4},
                        {"product_code": "thamlotchansh160i125i", "quantity": 1, "prob": 0.6},
                    ],
                    "Air Blade 160/125": [
                        {"product_code": "opchanbuntruoc", "quantity": 1, "prob": 0.5},
                        {"product_code": "opchanbunsau", "quantity": 1, "prob": 0.4},
                        {"product_code": "opbaulocgio", "quantity": 1, "prob": 0.4},
                        {"product_code": "opketnuoc", "quantity": 1, "prob": 0.4},
                        {"product_code": "opgacchansau", "quantity": 1, "prob": 0.4},
                        {"product_code": "changiomatdongho", "quantity": 1, "prob": 0.4},
                        {"product_code": "opkettannhiet", "quantity": 1, "prob": 0.4},
                        {"product_code": "opmatnatruoc", "quantity": 1, "prob": 0.4},
                        {"product_code": "oppo", "quantity": 1, "prob": 0.4},
                        {"product_code": "thamlotchan", "quantity": 1, "prob": 0.6},
                    ],
                    "VARIO 160": [
                        {"product_code": "opbaulocgiovario160", "quantity": 1, "prob": 0.5},
                        {"product_code": "oppovario160", "quantity": 1, "prob": 0.4},
                        {"product_code": "opduoipovario160", "quantity": 1, "prob": 0.2},
                        {"product_code": "optaydatsauvario160", "quantity": 1, "prob": 0.4},
                        {"product_code": "changiomatdonghoabsvario160", "quantity": 1, "prob": 0.2},
                        {"product_code": "changiomatdonghocbsvario160", "quantity": 1, "prob": 0.2},
                        {"product_code": "thamlotchanvario160", "quantity": 1, "prob": 0.6},
                    ],
                    "SH Mode 125": [
                        {"product_code": "opchanbunsaushmode", "quantity": 1, "prob": 0.5},
                        {"product_code": "opchanbuntruocshmode", "quantity": 1, "prob": 0.4},
                        {"product_code": "opbaulocgioshmode", "quantity": 1, "prob": 0.4},
                        {"product_code": "opposhmode", "quantity": 1, "prob": 0.4},
                        {"product_code": "opdensoibiensoshmode", "quantity": 1, "prob": 0.4},
                        {"product_code": "opgacchansaushmode", "quantity": 1, "prob": 0.4},
                        {"product_code": "opkettannhietshmode", "quantity": 1, "prob": 0.4},
                        {"product_code": "optaydatsaushmode", "quantity": 1, "prob": 0.4},
                        {"product_code": "thamlotchanshmode125", "quantity": 1, "prob": 0.6},
                        {"product_code": "botemtrangtrixanh", "quantity": 1, "prob": 0.2},
                        {"product_code": "botemtrangtrixam", "quantity": 1, "prob": 0.2},
                        {"product_code": "botemtrangtrinau", "quantity": 1, "prob": 0.2},
                        {"product_code": "botemtrangtrido", "quantity": 1, "prob": 0.2},
                        {"product_code": "botemtrangtricam", "quantity": 1, "prob": 0.2},
                    ],
                    "LEAD ABS": [
                        {"product_code": "opchanbuntruoclead", "quantity": 1, "prob": 0.5},
                        {"product_code": "opchanbunsaulead", "quantity": 1, "prob": 0.4},
                        {"product_code": "opbaulocgiolead", "quantity": 1, "prob": 0.4},
                        {"product_code": "opbolead", "quantity": 1, "prob": 0.4},
                        {"product_code": "boopgacchansautaiphailead", "quantity": 1, "prob": 0.4},
                        {"product_code": "opketannhietlead", "quantity": 1, "prob": 0.4},
                        {"product_code": "opmatnatruoclead", "quantity": 1, "prob": 0.4},
                        {"product_code": "opnapbinhxanglead", "quantity": 1, "prob": 0.4},
                        {"product_code": "thamlotchanlead", "quantity": 1, "prob": 0.6},
                        {"product_code": "botemtrangtribacden", "quantity": 1, "prob": 0.2},
                        {"product_code": "botemtrangtrixamcam", "quantity": 1, "prob": 0.2},
                    ],
                    "Wave Alpha phiên bản cổ điển": [
                        {"product_code": "temdam84hondabike", "quantity": 1, "prob": 0.3},
                    ],
                    "Super Cub C125": [
                        {"product_code": "giachohangsausupercub", "quantity": 1, "prob": 0.3},
                        {"product_code": "boopchanbuntruocsuperclub", "quantity": 1, "prob": 0.3},
                    ],
                    "CBR150R": [
                        {"product_code": "tamdannapbinhxang", "quantity": 1, "prob": 0.5},
                        {"product_code": "napdayvanlop", "quantity": 1, "prob": 0.4},
                        {"product_code": "tamdangiuabinhxang", "quantity": 1, "prob": 0.4},
                        {"product_code": "napchupdauphanh", "quantity": 1, "prob": 0.4},
                        {"product_code": "temvanh", "quantity": 1, "prob": 0.4},
                        {"product_code": "gacdechansau", "quantity": 1, "prob": 0.4},
                        {"product_code": "giadechanchinh", "quantity": 1, "prob": 0.4},
                        {"product_code": "chanchongsau", "quantity": 1, "prob": 0.4},
                    ],
                    "WINNER X 2024": [
                        {"product_code": "opchanbunsauwinnerx", "quantity": 1, "prob": 0.5},
                        {"product_code": "opchanbuntruocwinnerx", "quantity": 1, "prob": 0.4},
                        {"product_code": "chanbuntrongwinnerx", "quantity": 1, "prob": 0.4},
                        {"product_code": "oppowinnerx", "quantity": 1, "prob": 0.4},
                        {"product_code": "opduoipowinnerx", "quantity": 1, "prob": 0.2},
                        {"product_code": "opmatnatruocwinnerx", "quantity": 1, "prob": 0.4},
                        {"product_code": "opthanxetraiphaiwinnerx", "quantity": 1, "prob": 0.4},
                        {"product_code": "opmatdonghowinnerx", "quantity": 1, "prob": 0.4},
                        {"product_code": "hopdungdienthoaiwinnerx", "quantity": 1, "prob": 0.2},
                    ],

                }
                return combos.get(product_name, [])

for date in date_range:
    season = get_season(date)
    for p in products:
        product_name = p["product_name"]
        vehicle_type = p["vehicle_type"]

        # Thiết lập xác suất mua theo dòng xe (giữ nguyên logic hiện tại)
        if any(kw in product_name for kw in ["Air Blade", "VISION", "Wave Alpha 110", "Lead", "Wave RSX", "SH Mode 125", "Blade"]):
            base_probability = 0.9
        elif vehicle_type == "Xe Tay Ga":
            base_probability = 0.7
        elif vehicle_type == "Xe Số":
            base_probability = 0.7
        else:  # Xe Côn Tay
            base_probability = 0.2

        # Điều chỉnh xác suất theo mùa
        if season == "Xuân":
            adjusted_probability = base_probability * 1.2
        elif season == "Hạ":
            adjusted_probability = base_probability * 0.9
        elif season == "Thu":
            adjusted_probability = base_probability * 1.4
        else:  # Đông
            adjusted_probability = base_probability * 1.3

        if random.random() < adjusted_probability:
            order_count += 1
            order_id = f"ORD{date.strftime('%Y%m%d')}{order_count:03d}"
            quantity = random.randint(1, 3)

            # Thêm sản phẩm chính
            data.append({
                "order_id": order_id,
                "product_code": p["product_code"],
                "product_name": product_name,
                "vehicle_type": vehicle_type,
                "price": f"{float(p['price'].replace('.', '')):.3f}",
                "quantity": quantity,
                "order_date": date.strftime("%Y-%m-%d")
            })

            for combo_acc in get_combo_accessories(p["product_name"]):
                if random.random() < combo_acc["prob"]:
                    acc = next((a for a in accessories if a["product_code"] == combo_acc["product_code"]), None)
                    if acc:
                        data.append({
                            "order_id": order_id,
                            "product_code": acc["product_code"],
                            "product_name": acc["product_name"],
                            "vehicle_type": acc["vehicle_type"],
                            "price": f"{float(acc['price'].replace('.', '')):.3f}",
                            "quantity": combo_acc["quantity"],
                            "order_date": date.strftime("%Y-%m-%d")
                        })


            # ➕ 70% xác suất thêm phụ kiện liên quan
            if random.random() < 0.7:
                main_product_name_lower = product_name.lower().strip()

                # Xác định nhóm xe hiện tại
                is_xe_tay_ga = any(x.lower() == product_name.lower() for x in xe_tay_ga_list)
                is_xe_so = any(x.lower() == product_name.lower() for x in xe_so_list)
                is_xe_con_tay_bigbike = any(x.lower() == product_name.lower() for x in xe_con_tay_bigbike_list)

                # Tìm phụ kiện liên quan chính xác theo tên sản phẩm (đúng nguyên chữ)
                related_accessories = []

                # Lọc phụ kiện theo nhóm xe để tránh nhầm lẫn
                if is_xe_tay_ga:
                    # Lấy phụ kiện có chứa tên xe tay ga, loại trừ phụ kiện của xe côn tay lớn hoặc Winner X
                    related_accessories = [
                        acc for acc in accessories
                        if product_name.lower() in acc["product_name"].lower()
                        and not any(bad_kw in acc["product_name"].lower() for bad_kw in
                                    [x.lower() for x in xe_con_tay_bigbike_list])
                    ]
                elif is_xe_so:
                    # Lấy phụ kiện có chứa tên xe số
                    related_accessories = [
                        acc for acc in accessories
                        if product_name.lower() in acc["product_name"].lower()
                    ]
                elif is_xe_con_tay_bigbike:
                    # Lấy phụ kiện chứa tên xe côn tay lớn, loại trừ phụ kiện xe tay ga
                    related_accessories = [
                        acc for acc in accessories
                        if product_name.lower() in acc["product_name"].lower()
                        and not any(bad_kw in acc["product_name"].lower() for bad_kw in
                                    [x.lower() for x in xe_tay_ga_list])
                    ]
                else:
                    # Trường hợp không xác định nhóm xe rõ, lấy phụ kiện chứa tên xe bình thường
                    related_accessories = [
                        acc for acc in accessories
                        if product_name.lower() in acc["product_name"].lower()
                    ]

                # Nếu sản phẩm không phải VARIO thì loại bỏ phụ kiện VARIO (giữ logic cũ)
                if "vario" not in product_name.lower():
                    related_accessories = [
                        acc for acc in related_accessories
                        if "vario" not in acc["product_name"].lower()
                    ]

                # Chọn phụ kiện nếu có
                if related_accessories:
                    num_accessories = random.randint(2, 4)
                    selected_accessories = random.sample(related_accessories, min(len(related_accessories), num_accessories))
                    for accessory in selected_accessories:
                        acc_quantity = random.randint(1, 2)
                        data.append({
                            "order_id": order_id,
                            "product_code": accessory["product_code"],
                            "product_name": accessory["product_name"],
                            "vehicle_type": accessory["vehicle_type"],
                            "price": f"{float(accessory['price'].replace('.', '')):.3f}",
                            "quantity": acc_quantity,
                            "order_date": date.strftime("%Y-%m-%d")
                        })

            # 30% khách mua mũ bảo hiểm
            if random.random() < 0.3:
                helmet_accessories = [acc for acc in accessories if "mu" in acc["product_name"].lower()]
                if helmet_accessories:
                    helmet = random.choice(helmet_accessories)
                    data.append({
                        "order_id": order_id,
                        "product_code": helmet["product_code"],
                        "product_name": helmet["product_name"],
                        "vehicle_type": helmet["vehicle_type"],
                        "price": f"{float(helmet['price'].replace('.', '')):.3f}",
                        "quantity": 1,
                        "order_date": date.strftime("%Y-%m-%d")
                    })

            # Móc khóa hoặc phụ tùng thông minh – 40% xác suất cho Xe Tay Ga
            if vehicle_type == "Xe Tay Ga" and random.random() < 0.4:
                smart_keys = [
                    acc for acc in accessories 
                    if "móc" in acc["product_name"].lower() or "opsmartkey" in acc["product_name"].lower()
                ]
                if smart_keys:
                    selected = random.choice(smart_keys)
                    data.append({
                        "order_id": order_id,
                        "product_code": selected["product_code"],
                        "product_name": selected["product_name"],
                        "vehicle_type": selected["vehicle_type"],
                        "price": f"{float(selected['price'].replace('.', '')):.3f}",
                        "quantity": 1,
                        "order_date": date.strftime("%Y-%m-%d")
                    })

            # Phụ kiện có vehicle_type là "Phụ Tùng" → 30% mua thêm bất kể xe gì
            if random.random() < 0.3:
                extra_parts = [
                    acc for acc in accessories 
                    if acc["vehicle_type"] == "Phụ Tùng"
                ]
                if extra_parts:
                    selected = random.choice(extra_parts)
                    data.append({
                        "order_id": order_id,
                        "product_code": selected["product_code"],
                        "product_name": selected["product_name"],
                        "vehicle_type": selected["vehicle_type"],
                        "price": f"{float(selected['price'].replace('.', '')):.3f}",
                        "quantity": 1,
                        "order_date": date.strftime("%Y-%m-%d")
                    })

# Xuất thành file CSV
df = pd.DataFrame(data)
df.to_csv("motorcycle_user_purchases_2024.csv", index=False, encoding="utf-8-sig")
print("✅ File motorcycle_user_purchases_2024.csv đã bao gồm đơn xe và phụ kiện.")
