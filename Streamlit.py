import streamlit as st
from streamlit_option_menu import option_menu
import pandas as pd
@st.cache_resource
def load_data():
    return []

with st.sidebar:
    selected = option_menu(
        menu_title="โปรแกรมบันทึกการบ้าน",
        options=["หน้าหลัก","บันทึกภาระงาน",],
        icons=["house","pencil"],
        menu_icon="bell",
        default_index=0,
    )


if selected == "หน้าหลัก":
    st.title("สวัสดี! ยินดีต้อนรับสู่โปรแกรมบันทึกการบ้าน")
    st.subheader("หน้าหลัก")
    st.subheader ("การบ้านที่ต้องทำทั้งหมด")
    st.write(pd.DataFrame(load_data()))

if selected == "บันทึกภาระงาน":
    with st.form("บันทึกภาระงาน"):
        st.title("สวัสดี! ยินดีต้อนรับสู่โปรแกรมบันทึกการบ้าน")
        st.subheader("บันทึกภาระงาน")
        st.subheader("ระบุการบ้าน")
     
        lesson = st.selectbox("ระบุวิชาการบ้าน",["คณิตศาสตร์","วิทยาศาสตร์","ภาษาอังกฤษ","ภาษาไทย","สังคมศึกษา"])
        ty = st.radio("ประเภทการบ้าน",["งานเดี่ยว","งานกลุ่ม"])
        ty2 = st.multiselect("ลักษณะการบ้าน",["อ่านหนังสือ","อัดคลิปวิดีโอ","สอบเก็บคะแนน","นำเสนอ","ใบงาน","infographic"],"ใบงาน")
        ty3 = st.text_input("ระบุรายละเอียดอื่นๆ (ถ้ามี)","ไม่มี")
        
        st.subheader("ระบุวันที่ เวลา กำหนดส่ง")
        date = st.date_input("ระบุวัน / เดือน / ปี")
        time = st.time_input("ระบุเวลา")
        submitted = st.form_submit_button("บันทึกการบ้าน")
        if submitted:
            st.success("บันทึกการบ้านเรียบร้อยแล้ว! สามารถตรวจสอบการบ้านที่บันทึกได้ที่หน้าหลัก")
            load_data().append({"วิชา": lesson, "ประเภทการบ้าน": ty, "ลักษณะการบ้าน": ty2, "รายละเอียดอื่น ๆ": ty3, "วันที่กำหนด": date, "เวลาที่กำหนด": time})

