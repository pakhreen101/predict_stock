import streamlit as st
import numpy as np
import pandas as pd
import datetime as datetime

import plotly.graph_objects as go
import sklearn.preprocessing
import sklearn.linear_model
import sklearn.model_selection
from PIL import Image
import yfinance as yf
st.title("AIで株価予測アプリ")
st.write('AIを使って、株価を予測してみましょう')

image=Image.open('stock_predict.png')
st.image(image,use_container_width=True)
st.write('あくまでAIによる予測です()。こちらのアプリのよるや損失は')
st.header("株価の")
stock_name=st.text_input("例：AAPL, FB,SFTBY(大丈夫.小文字どちらでも可")
stock_name=stock_name.upper()
Link='https://search.sbisec.co.jp/v2/popwin/info/stock/pop6040_usequity_list.html'
st.markdown(link)
st.write('については上のリング(SBI証券)をご参照ください')
