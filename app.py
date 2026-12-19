import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("Hệ thống tính điểm & thống kê sinh viên")

data = {
    "Hoten": [
        "Nguyen Duy Tien", "Truong Minh Hoang", "Nguyen Ngoc Doan",
        "Nguyen Thi Anh Thu", "Dao Le Ha Phuong", "Nguyen Thi Bich Thuan",
        "Vo Ha Nghia Dung", "Nguyen Ha Anh", "Pham Thuy Thuy", "Do Thi Nhu Phuong"
    ],
    "Chuyencan": [8, 9, 7, 9, 8, 10, 9, 8, 7, 10],
    "Giuaky": [7, 8, 8, 9, 7, 10, 8, 7, 8, 9],
    "Cuoiky": [8, 9, 9, 10, 8, 10, 9, 8, 8, 9]
}

uploaded = st.file_uploader("Tải tệp CSV (tùy chọn)", type="csv")
df = pd.read_csv(uploaded) if uploaded is not None else pd.DataFrame(data)

df["Tong_ket"] = (
    df["Chuyencan"] * 0.2 + df["Giuaky"] * 0.3 + df["Cuoiky"] * 0.5
).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

st.subheader("Bảng điểm tổng kết")
st.dataframe(df, use_container_width=True)

st.subheader("Thống kê lớp")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm trung bình", f"{df['Tong_ket'].mean():.2f}")
c2.metric("Điểm cao nhất", f"{df['Tong_ket'].max():.2f}")
c3.metric("Điểm thấp nhất", f"{df['Tong_ket'].min():.2f}")
c4.metric("Số SV đạt (>= 5)", f"{(df['Tong_ket'] >= 5).sum()}/{len(df)}")

st.subheader("Biểu đồ điểm tổng kết")
df_sorted = df.sort_values("Tong_ket", ascending=True)
fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(df_sorted["Hoten"], df_sorted["Tong_ket"], color="cornflowerblue")
ax.set_xlim(0, 10)
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
st.pyplot(fig)
