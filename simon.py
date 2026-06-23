

import streamlit as st

st.title("NLP Demo App")
st.header("Phân tích văn bản")
st.subheader("Kết quả dự đoán")
st.text("Đây là văn bản thông thường.")
st.markdown("**Streamlit** hỗ trợ *Markdown*.")
st.latex(r"p(y|x) = \frac{p(x|y)p(y)}{p(x)}")
label = "Positive"
st.write("Nhãn dự đoán:", label)