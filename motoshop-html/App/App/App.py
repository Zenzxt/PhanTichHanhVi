# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder
import json

# Tùy chỉnh hiển thị
st.set_page_config(page_title="Phân tích hành vi mua xe", layout="wide")
st.title("🚗 Ứng dụng phân tích hành vi khách hàng mua xe")

# Tải dữ liệu
@st.cache_data
def load_data():
    behavior_df = pd.read_csv(r'C:\Users\Asus\OneDrive\Tài liệu\KhaiPhaDuLieu\DoAn\DoAn\taoFileCSVLuotXem\taoFileCSVLuotXem\motorcycle_user_behavior_2024.csv')
    purchase_df = pd.read_csv(r'C:\Users\Asus\OneDrive\Tài liệu\KhaiPhaDuLieu\DoAn\DoAn\taoFileCSVLuotMua\taoFileCSVLuotMua\motorcycle_user_purchases_2024.csv')
    behavior_df['date'] = pd.to_datetime(behavior_df['date'])
    purchase_df['order_date'] = pd.to_datetime(purchase_df['order_date'])
    return behavior_df, purchase_df

behavior_df, purchase_df = load_data()

# --- Bộ lọc giao diện ---
st.sidebar.header("🎛️ Bộ lọc dữ liệu")

# Bộ lọc mùa
seasons = ['Spring', 'Summer', 'Autumn', 'Winter']
selected_season = st.sidebar.multiselect("Chọn mùa:", seasons, default=seasons)

# Bộ lọc loại xe
vehicle_types = behavior_df['vehicle_type'].unique().tolist()
selected_types = st.sidebar.multiselect("Chọn loại xe:", vehicle_types, default=vehicle_types)

# Chuyển đổi kiểu dữ liệu
behavior_df['price'] = behavior_df['price'].astype(str).str.replace('.', '').astype(float)
purchase_df['price'] = purchase_df['price'].astype(str).str.replace('.', '').astype(float)

# Gán mùa vào purchase_df và behavior_df
purchase_df['season'] = pd.cut(purchase_df['order_date'].dt.month,
                                bins=[0, 3, 6, 9, 12],
                                labels=['Spring', 'Summer', 'Autumn', 'Winter'])
behavior_df['season'] = pd.cut(behavior_df['date'].dt.month,
                                bins=[0, 3, 6, 9, 12],
                                labels=['Spring', 'Summer', 'Autumn', 'Winter'])

# Áp dụng bộ lọc
filtered_behavior = behavior_df[
    behavior_df['season'].isin(selected_season) & 
    behavior_df['vehicle_type'].isin(selected_types)
]

filtered_purchase = purchase_df[
    purchase_df['season'].isin(selected_season) & 
    purchase_df['vehicle_type'].isin(selected_types)
]


# --- PHÂN TÍCH 1: Tổng số lượng mua theo mùa ---
st.header("📊 Phân tích xu hướng mua xe theo mùa")

# Thêm cột season
season_purchase = filtered_purchase.copy()
season_purchase['season'] = pd.cut(
    filtered_purchase['order_date'].dt.month,
    bins=[0, 3, 6, 9, 12],
    labels=['Spring', 'Summer', 'Autumn', 'Winter']
)

# Tổng số lượng mua theo mùa
season_summary = season_purchase.groupby('season')['quantity'].sum().reset_index()

# Vẽ biểu đồ tổng xe theo mùa
fig1, ax1 = plt.subplots()
sns.barplot(data=season_summary, x='season', y='quantity', palette='Set2', ax=ax1)

# Thêm nhãn tổng số trên từng cột
for i, row in season_summary.iterrows():
    ax1.text(i, row['quantity'] + 5, f"{int(row['quantity'])}", ha='center', va='bottom', fontsize=10)

ax1.set_title('Tổng số lượng xe được mua theo mùa')
ax1.set_xlabel('Mùa')
ax1.set_ylabel('Số lượng xe bán ra')
st.pyplot(fig1)

# --- Biểu đồ phụ: phân tích theo loại xe theo mùa ---
st.subheader("📈 Phân tích theo từng loại xe theo mùa")

# Gom nhóm theo mùa + loại xe
season_vehicle_summary = season_purchase.groupby(['season', 'vehicle_type'])['quantity'].sum().reset_index()

# Vẽ biểu đồ cột nhóm
fig2, ax2 = plt.subplots(figsize=(8, 5))
barplot = sns.barplot(
    data=season_vehicle_summary,
    x='season',
    y='quantity',
    hue='vehicle_type',
    palette='Pastel1',
    ax=ax2
)

for p in barplot.patches:
    height = p.get_height()
    if height > 0:
        ax2.text(
            p.get_x() + p.get_width() / 2.,
            height + 3,
            f'{int(height)}',
            ha='center',
            va='bottom',
            fontsize=9
        )

ax2.set_title("Số lượng xe bán ra theo mùa và loại xe")
ax2.set_xlabel("Mùa")
ax2.set_ylabel("Số lượng xe")
ax2.legend(title="Loại xe")
st.pyplot(fig2)

# --- Biểu đồ mới: Tổng doanh thu từng loại xe theo mùa ---
st.subheader("💰 Doanh thu theo mùa và loại xe")

# Tính doanh thu cho mỗi đơn hàng
season_purchase['revenue'] = season_purchase['quantity'] * season_purchase['price']

# Gom nhóm theo mùa + loại xe để tính tổng doanh thu
revenue_summary = season_purchase.groupby(['season', 'vehicle_type'])['revenue'].sum().reset_index()

# Vẽ biểu đồ doanh thu
fig3, ax3 = plt.subplots(figsize=(8, 5))
revenue_plot = sns.barplot(
    data=revenue_summary,
    x='season',
    y='revenue',
    hue='vehicle_type',
    palette='Set3',
    ax=ax3
)

for p in revenue_plot.patches:
    height = p.get_height()
    if height > 0:
        ax3.text(
            p.get_x() + p.get_width() / 2.,
            height + max(revenue_summary['revenue']) * 0.01,
            f"{int(height):,}",
            ha='center',
            va='bottom',
            fontsize=9
        )

ax3.set_title("Tổng doanh thu theo mùa và loại xe")
ax3.set_xlabel("Mùa")
ax3.set_ylabel("Doanh thu (VNĐ)")
ax3.legend(title="Loại xe")
st.pyplot(fig3)
 
# --- PHÂN TÍCH 2: Top sản phẩm bán chạy nhất ---
st.header("🏆 Top sản phẩm bán chạy nhất")

top_n = st.slider("Chọn số lượng sản phẩm top:", min_value=5, max_value=20, value=10)

top_products = filtered_purchase.groupby(['product_code', 'product_name'])['quantity'].sum().reset_index()
top_products = top_products.sort_values(by='quantity', ascending=False).head(top_n)

st.dataframe(top_products)

bar_height = 0.8  
fig_height = top_n * bar_height

# Vẽ biểu đồ
fig_top, ax_top = plt.subplots(figsize=(12, fig_height))
barplot = sns.barplot(
    data=top_products,
    x='quantity',
    y='product_name',
    palette='coolwarm',
    ax=ax_top,
    ci=None
)

for bar in barplot.patches:
    ax_top.text(
        bar.get_width() + 5,                      
        bar.get_y() + bar.get_height() / 2,       
        f'{int(bar.get_width())}',                
        va='center',
        ha='left',
        fontsize=10,
        color='black'
    )

ax_top.set_title("Top sản phẩm bán chạy", fontsize=14)
ax_top.set_xlabel("Số lượng", fontsize=12)
ax_top.set_ylabel("Tên sản phẩm", fontsize=12)
ax_top.set_xlim(0, top_products['quantity'].max() * 1.1)

# Giảm cỡ chữ nhãn nếu tên sản phẩm dài
ax_top.tick_params(axis='y', labelsize=10)
ax_top.tick_params(axis='x', labelsize=10)

st.pyplot(fig_top, clear_figure=True)

# Chỉ giữ các cột cần thiết và thêm đường dẫn ảnh
product_info = filtered_behavior[['product_code', 'product_name', 'vehicle_type', 'price']].drop_duplicates()
top_products_export = top_products.merge(
    product_info[['product_code', 'vehicle_type']], on='product_code', how='left'
)
top_products_export['image_url'] = top_products_export['product_code'].apply(
    lambda code: f'images/{code}-6.png'
)

# Xuất thành file JSON (ghi đè mỗi lần chạy app)
top_products_export[['product_name', 'quantity', 'image_url']].to_json(
    "top_selling_products.json", orient="records", force_ascii=False, indent=2
)

# --- PHÂN TÍCH 3: Top các xe có doanh thu cao nhất ---
st.header("🏅 Top xe có doanh thu cao nhất")

# Tính doanh thu cho từng sản phẩm
product_revenue = filtered_purchase.copy()
product_revenue['revenue'] = product_revenue['quantity'] * product_revenue['price']

# Gom nhóm theo mã xe + tên xe để tránh trùng tên nhưng khác phiên bản
top_products = product_revenue.groupby(
    ['product_code', 'product_name']
)['revenue'].sum().reset_index()

# Lấy top 10 sản phẩm có doanh thu cao nhất
top_products = top_products.sort_values(by='revenue', ascending=False).head(10)

# 1. 📋 Hiển thị bảng dữ liệu
st.subheader("📋 Bảng: Top các dòng xe có doanh thu cao nhất")
st.dataframe(top_products.style.format({"revenue": "{:,.0f} VNĐ"}))

# 2. 📊 Biểu đồ doanh thu
st.subheader("📊 Biểu đồ: Doanh thu của các dòng xe bán chạy nhất")

fig4, ax4 = plt.subplots(figsize=(10, 6))
sns.barplot(
    data=top_products,
    y='product_name',
    x='revenue',
    palette='coolwarm',
    errorbar=None,   
    ax=ax4
)

# Hiển thị số doanh thu trên mỗi cột
for i in ax4.containers:
    ax4.bar_label(i, fmt='{:,.0f} VNĐ', label_type='edge', fontsize=9)

ax4.set_title("Top các dòng xe có doanh thu cao nhất")
ax4.set_xlabel("Doanh thu (VNĐ)")
ax4.set_ylabel("Tên xe")
st.pyplot(fig4)

# --- PHÂN TÍCH 4: Phân cụm dòng xe ưa chuộng bằng KMeans ---
st.header("🤖 Phân cụm dòng xe được ưa chuộng (K-Means Clustering)")

view_summary = filtered_behavior.groupby('product_code')[['views']].sum().reset_index()
purchase_summary = filtered_purchase.groupby('product_code')[['quantity']].sum().reset_index()
summary = pd.merge(view_summary, purchase_summary, on='product_code', how='inner')

product_info = filtered_behavior[['product_code', 'product_name', 'vehicle_type', 'price']].drop_duplicates()
full_df = pd.merge(summary, product_info, on='product_code', how='left')

features = full_df[['views', 'quantity', 'price']]
scaler = StandardScaler()
features_scaled = scaler.fit_transform(features)

kmeans = KMeans(n_clusters=3, random_state=42)
full_df['cluster'] = kmeans.fit_predict(features_scaled)

cluster_order = full_df.groupby('cluster')['quantity'].mean().sort_values(ascending=False).index.tolist()
cluster_labels = {cluster: f'Cụm {i+1} (Phổ biến {["nhất", "trung bình", "thấp"][i]})' for i, cluster in enumerate(cluster_order)}
full_df['cluster_label'] = full_df['cluster'].map(cluster_labels)

fig2, ax2 = plt.subplots()
sns.scatterplot(data=full_df, x='views', y='quantity', hue='cluster_label', palette='Set1', s=100, ax=ax2)
ax2.set_title('Phân cụm các dòng xe theo lượt xem và lượng mua')
st.pyplot(fig2)

# Hiển thị thông tin chi tiết từng cụm
st.subheader("📌 Chi tiết các cụm:")
for label in full_df['cluster_label'].unique():
    st.markdown(f"### {label}")
    st.dataframe(full_df[full_df['cluster_label'] == label][['product_name', 'vehicle_type', 'views', 'quantity', 'price']].sort_values(by='quantity', ascending=False))

# --- PHÂN TÍCH 5: Luật kết hợp sản phẩm (Apriori) ---
st.header("🧠 Phân tích luật kết hợp sản phẩm (Apriori)")

# Tạo danh sách các sản phẩm được mua theo từng order_id
order_product_df = purchase_df.groupby('order_id')['product_name'].apply(list).reset_index()

te = TransactionEncoder()
te_ary = te.fit(order_product_df['product_name']).transform(order_product_df['product_name'])
df_encoded = pd.DataFrame(te_ary, columns=te.columns_)

# Tìm tập phổ biến với min_support (có thể điều chỉnh)
frequent_itemsets = apriori(df_encoded, min_support=0.05, use_colnames=True)

# Sinh luật kết hợp
rules = association_rules(frequent_itemsets, metric="lift", min_threshold=1.0)
rules = rules.sort_values(by='lift', ascending=False)

# Hiển thị bảng luật
st.subheader("📋 Các luật kết hợp sản phẩm phổ biến")
if not rules.empty:
    # Hiển thị bảng luật với chuyển đổi tạm thời khi hiển thị
    rules_display = rules.copy()
    rules_display['antecedents'] = rules_display['antecedents'].apply(lambda x: ', '.join(list(x)))
    rules_display['consequents'] = rules_display['consequents'].apply(lambda x: ', '.join(list(x)))
    st.dataframe(rules_display[['antecedents', 'consequents', 'support', 'confidence', 'lift']])

    st.caption(f"Tổng cộng: {len(rules_display)} luật kết hợp đủ điều kiện.")

    # Diễn giải luật kết hợp
    st.subheader("🧾 Gợi ý từ các luật kết hợp:")
    for idx, row in rules.head(5).iterrows():
        antecedents = ', '.join(list(row['antecedents']))
        consequents = ', '.join(list(row['consequents']))
        st.markdown(
            f"👉 **Nếu khách mua:** _{antecedents}_ → **Nên gợi ý:** _{consequents}_ "
            f"(Confidence: {row['confidence']:.2f}, Lift: {row['lift']:.2f})"
        )
else:
    st.info("Không tìm thấy luật kết hợp nào với ngưỡng support hiện tại.")

# Lọc các luật có confidence và lift cao (confidence >= 0.5, lift >= 1.2)
filtered_rules = rules[
    (rules['confidence'] >= 0.5) & 
    (rules['lift'] >= 1.2)
]

# Tạo dictionary lưu gợi ý theo từng sản phẩm gốc (antecedent)
recommendations = {}

# Lấy bảng thông tin sản phẩm gồm product_name và price
product_price_dict = purchase_df[['product_name', 'price']].drop_duplicates().set_index('product_name')['price'].to_dict()

for _, row in rules.iterrows():
    antecedent = list(row['antecedents'])[0]  
    consequent = list(row['consequents'])[0]  

    if antecedent not in recommendations:
        recommendations[antecedent] = {
            "price": product_price_dict.get(antecedent, None),
            "recommendations": []
        }

    recommendations[antecedent]["recommendations"].append({
        "product": consequent,
        "confidence": round(row['confidence'], 2),
        "lift": round(row['lift'], 2)
    })

# Ghi ra file JSON
with open("product_recommendations.json", "w", encoding="utf-8") as f:
    json.dump(recommendations, f, ensure_ascii=False, indent=2)
