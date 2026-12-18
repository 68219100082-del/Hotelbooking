import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="HOTEL ROOM BOOKING",
    page_icon="🏨"
)

#กำหนดราคาตั๋ว
prices = {
    "Standard":800,
    "Superior":1200,
    "Deluxe":1800
}

#แสดงหัวข้อเว็บไซต์
st.title("🏨HOTEL ROOM BOOKING")
st.write("ระบบจองห้องโรงแรม")

st.divider()

#แสดงประเภทตั๋ว
st.subheader("ประเภทห้อง")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("Standard")
  st.write("800 บาท/คืน")

with col2:
  st.info("Superior")
  st.write("1200 บาท/คืน")

with col3:
  st.info("Deluxe")
  st.write("1800 บาท/คืน")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("แบบฟอร์มสั่งจอง")
name = st.text_input("ชื่อผู้จอง")
room = st.selectbox(
    "เลือกประเภทห้อง",
    ["Standard","Superior","Deluxe"]
)
quantity = st.number_input(
    "จำนวนห้อง",
    min_value =1,
    max_value =10,
    value =1
)

#คำนวณราคาตั๋ว
price = prices[room]
total = price * quantity

st.write("ราคาต่อห้อง: ",price,"บาท")
st.write("จำนวน: ",quantity,"ใบ")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการจอง"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้จอง")
  else:
    st.success("จองเสร็จเรียบร้อยแล้ว!")

    st.subheader("สรุปคำสั่งซื้อ")

    st.write("ชื่อผู้จอง:",name)
    st.write("ประเภทห้อง:",room)
    st.write("จำนวน:",quantity,"ใบ")
    st.write("ราคาต่อห้อง:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("BOOKING MUSIC FESTIVAL")
