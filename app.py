import streamlit as st
import pandas as pd
import numpy as np

st.title('아~내가드디어 다커서 앱도 만들고')

st.write("기특하기 짝이 없는 저의 개쩌는 앱을 보세요:")
st.write(pd.DataFrame({
    'first column': [1, 2, 3, 4],
    'second column': [10, 20, 30, 40]
}))
