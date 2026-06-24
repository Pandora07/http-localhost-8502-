import streamlit as st

# --- Cấu hình giao diện ---
st.set_page_config(page_title="UFM Grade Calculator", page_icon="🎓", layout="centered")

# CSS Tuỳ chỉnh màu sắc cho từng mức điểm
st.markdown("""
<style>
    div[data-testid="stMetricValue"] { color: #00e5ff; } /* Màu cyan cho số liệu */
    .grade-A { color: #2ecc71; font-weight: bold; font-size: 28px;} /* Xanh lá */
    .grade-B { color: #3498db; font-weight: bold; font-size: 28px;} /* Xanh dương */
    .grade-C { color: #f1c40f; font-weight: bold; font-size: 28px;} /* Vàng */
    .grade-D { color: #e67e22; font-weight: bold; font-size: 28px;} /* Cam */
    .grade-F { color: #e74c3c; font-weight: bold; font-size: 28px;} /* Đỏ */
</style>
""", unsafe_allow_html=True)

st.title("🎓 HỆ THỐNG TÍNH ĐIỂM ĐẠI HỌC UFM")
st.markdown("Tính điểm trung bình học phần (Điểm quá trình, giữa kì, cuối kì) và quy đổi sang hệ chữ (A+ đến F) chuẩn đại học.")

# --- SIDEBAR: Cấu hình Tỉ lệ điểm ---
st.sidebar.header("⚙️ Cấu hình Tỉ lệ điểm")
st.sidebar.info("Mỗi môn học ở UFM có thể có trọng số khác nhau. Hãy điều chỉnh cho đúng với môn của bạn nhé!")
w_qt = st.sidebar.number_input("Tỉ lệ Điểm Quá trình (%)", min_value=0, max_value=100, value=10, step=5)
w_gk = st.sidebar.number_input("Tỉ lệ Điểm Giữa kì (%)", min_value=0, max_value=100, value=30, step=5)
w_ck = st.sidebar.number_input("Tỉ lệ Điểm Cuối kì (%)", min_value=0, max_value=100, value=60, step=5)

# Kiểm tra tổng tỉ lệ có bằng 100% không
if w_qt + w_gk + w_ck != 100:
    st.sidebar.error("🚨 Lỗi: Tổng tỉ lệ của 3 cột điểm phải đúng bằng 100%!")

# --- MAIN: Khu vực nhập điểm ---
st.subheader("📝 Nhập điểm số của bạn (Hệ 10)")
col1, col2, col3 = st.columns(3)

with col1:
    diem_qt = st.number_input("Điểm Quá trình", min_value=0.0, max_value=10.0, value=8.0, step=0.1)
with col2:
    diem_gk = st.number_input("Điểm Giữa kì", min_value=0.0, max_value=10.0, value=7.5, step=0.1)
with col3:
    diem_ck = st.number_input("Điểm Cuối kì", min_value=0.0, max_value=10.0, value=8.0, step=0.1)

st.markdown("---")

# --- NÚT BẤM TÍNH TOÁN ---
if st.button("🚀 TÍNH ĐIỂM TỔNG KẾT (GPA)", type="primary", use_container_width=True):
    if w_qt + w_gk + w_ck == 100:
        # 1. Tính điểm tổng kết hệ 10 (Công thức trung bình gia quyền)
        tong_ket = (diem_qt * w_qt + diem_gk * w_gk + diem_ck * w_ck) / 100
        tong_ket = round(tong_ket, 1) # Làm tròn 1 chữ số thập phân
        
        # 2. Quy đổi sang thang điểm Chữ và GPA (Theo chuẩn tín chỉ chung của Bộ GD&ĐT / UFM)
        if tong_ket >= 9.0: letter, gpa, color = "A+", 4.0, "grade-A"
        elif tong_ket >= 8.5: letter, gpa, color = "A", 3.7, "grade-A"
        elif tong_ket >= 8.0: letter, gpa, color = "B+", 3.5, "grade-B"
        elif tong_ket >= 7.0: letter, gpa, color = "B", 3.0, "grade-B"
        elif tong_ket >= 6.5: letter, gpa, color = "C+", 2.5, "grade-C"
        elif tong_ket >= 5.5: letter, gpa, color = "C", 2.0, "grade-C"
        elif tong_ket >= 5.0: letter, gpa, color = "D+", 1.5, "grade-D"
        elif tong_ket >= 4.0: letter, gpa, color = "D", 1.0, "grade-D"
        else: letter, gpa, color = "F", 0.0, "grade-F"
        
        # 3. Hiển thị kết quả
        st.subheader("📊 KẾT QUẢ CỦA BẠN")
        
        # Dùng khung viền hiển thị đẹp mắt
        with st.container():
            c1, c2, c3 = st.columns(3)
            c1.metric("Điểm Tổng Kết (Hệ 10)", f"{tong_ket}")
            c2.markdown(f"**Xếp Loại:**<br><span class='{color}'>Điểm {letter}</span>", unsafe_allow_html=True)
            c3.metric("Điểm Tín Chỉ (GPA)", f"{gpa}")
        
        # 4. Đưa ra nhận xét
        st.write("") # Dòng trống
        if letter == "F":
            st.error("🚨 Rất tiếc, bạn chưa qua môn học này. Hãy cố gắng hơn ở học kỳ sau nhé!")
        elif letter in ["A+", "A"]:
            st.balloons() # Hiệu ứng thả bóng bay chúc mừng
            st.success("🎉 Xuất sắc! Chúc mừng bạn đạt điểm Giỏi/Xuất sắc!")
        elif letter in ["B+", "B"]:
            st.info("👍 Khá lắm! Chúc bạn tiếp tục giữ vững phong độ.")
        else:
            st.warning("💪 Bạn đã qua môn! Hãy nỗ lực thêm để cải thiện điểm số nhé.")
    else:
        st.error("Vui lòng chỉnh sửa Tỉ lệ điểm ở thanh công cụ bên trái sao cho tổng bằng 100% trước khi tính toán.")

# --- FOOTER BẢN QUYỀN ---
st.markdown("---")
st.markdown("<p style='text-align: center; color: gray;'>© 2026 Developed by <b>Đặng Phước Tiến Thu</b>. All rights reserved.</p>", unsafe_allow_html=True)
