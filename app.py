import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="QUẢN LÝ ĐIỂM SINH VIÊN", layout="wide")

# Tiêu đề đúng yêu cầu
st.title("QUẢN LÝ ĐIỂM SINH VIÊN-")

# Dữ liệu 10 sinh viên
data = {
    "Họ tên": [
        "Nguyen Duy Tien",
        "Truong Minh Hoang",
        "Nguyen Ngoc Doan",
        "Nguyen Thi Anh Thu",
        "Dao Le Ha Phuong",
        "Nguyen Thi Bich Thuan",
        "Vo Ha Nghia Dung",
        "Nguyen Ha Anh",
        "Pham Thuy Thuy",
        "Do Thi Nhu Phuong",
    ],
    "Chuyên cần": [8, 9, 7, 9, 8, 10, 9, 8, 7, 10],
    "Giữa kỳ": [7, 8, 8, 9, 7, 10, 8, 7, 8, 9],
    "Cuối kỳ": [8, 9, 9, 10, 8, 10, 9, 8, 8, 9],
}

df = pd.DataFrame(data)
df["Tổng kết"] = (
    df["Chuyên cần"] * 0.2 + df["Giữa kỳ"] * 0.3 + df["Cuối kỳ"] * 0.5
).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# Bảng điểm 10 sinh viên
st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

# Thống kê lớp
diem_tb = df["Tổng kết"].mean()
diem_max = df["Tổng kết"].max()
diem_min = df["Tổng kết"].min()
so_dat = int((df["Tổng kết"] >= 5.0).sum())

sv_max = ", ".join(df.loc[df["Tổng kết"] == diem_max, "Họ tên"].tolist())
sv_min = ", ".join(df.loc[df["Tổng kết"] == diem_min, "Họ tên"].tolist())

st.subheader("Thống kê chung")
st.write(f"**Điểm trung bình của lớp:** {diem_tb:.2f}")
st.write(f"**Sinh viên có điểm tổng kết cao nhất ({diem_max:.2f}):** {sv_max}")
st.write(f"**Sinh viên có điểm tổng kết thấp nhất ({diem_min:.2f}):** {sv_min}")
st.write(f"**Số sinh viên đạt (>= 5.0):** {so_dat}/{len(df)}")

# Tra cứu từng sinh viên bằng Selectbox
st.subheader("Tra cứu điểm theo sinh viên")
sv_chon = st.selectbox("Chọn sinh viên:", df["Họ tên"].tolist())
dong_sv = df[df["Họ tên"] == sv_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", dong_sv["Chuyên cần"])
c2.metric("Giữa kỳ", dong_sv["Giữa kỳ"])
c3.metric("Cuối kỳ", dong_sv["Cuối kỳ"])
c4.metric("Điểm tổng kết", f"{dong_sv['Tổng kết']:.2f}")
c5.metric("Xếp loại", dong_sv["Xếp loại"])

# Biểu đồ cột điểm tổng kết của 10 sinh viên
st.subheader("Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df["Họ tên"], df["Tổng kết"], color="cornflowerblue")
ax.set_ylim(0, 10)
ax.set_xlabel("Họ tên")
ax.set_ylabel("Điểm tổng kết")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
st.pyplot(fig)

# Cuối trang chữ nhỏ: Họ tên và MSSV
st.divider()
st.caption("Người thực hiện: Nguyễn Thị Bích Thuận — MSSV: 049308004391")
