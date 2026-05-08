import streamlit as st
import pandas as pd
from PIL import Image
import time
st.title("RESULTS ANALYSE🧑‍💻")
st.header("Performance Chart📊")
st.subheader("Don't be panic to check your results🧑‍🎓")
st.caption("note:Results were checked with the soft copy ,so fill the correct details")
st.write("----------------------------------------------------------------------------------------------------------------------------------------")
with st.form("Student Bio:"):
    name = st.text_input("Enter the student name:")
    Class =st.number_input("Enter Your class:",1,10)
    subject=["maths","science","Social science","tamil","english"]
    s1=st.number_input("maths mark:")
    s2=st.number_input("science mark:")
    s3=st.number_input("Social science mark:")
    s4=st.number_input("tamil mark:")
    s5=st.number_input("english mark:")
    marks=[s1,s2,s3,s4,s5]
    submit=st.form_submit_button("Submit")
    result={"subject":subject,"marks":marks}
   
    if submit:
        st.text("Academic Performance📈")
        p1=pd.DataFrame(result)
        st.line_chart(marks)

        sum=s1+s2+s3+s4+s5
        p2=(sum/500)*100
        if(p2>70):
            st.success("PASS")
            st.text("Good score ,work hard to score well!")
        elif(p2>35 and p2<70):
            st.success("PASS")
            st.text("Need's improvement")
        elif(p2<32):
            st.error("FAIL")
            st.text("Not Promoted")
        st.write("Average of your score:",p2)
        p3=st.file_uploader("upload the result copy:",type=['csv','png'])
st.write("---------------------------------------------------------------------------------------------------------------------------------------")
st.text("Attended and Not Attended studemts:")
X=st.radio("Select:",["conveying to the Principal","upload the proof for not attending the examination","Attended"])
if(X=="conveying to the Principal"):
    st.text("Grannted")
elif(X=="upload the proof for not attending the examination"):
    st.file_uploader("upload the proof",type=['jpg','png'])
elif(X=="Attended"):
    st.write("Check your overall results in the sidebar")

with st.sidebar.form("view your result:"):

    p5=st.text_input("Name:")
    p6=st.text_input("Roll NO.:")
    p7=st.form_submit_button("Ok")
    progress=st.progress(0)

if p7:
    for i in range(100):
        time.sleep(0.09)
        progress.progress(i+1)

    if(p6.endswith("2026") and p5==name):
        st.sidebar.success("confirmed")
        st.sidebar.write(f"hello {name} ,Here is your results:")
        st.sidebar.table(result)
    else:
        st.sidebar.error("invalid details")
