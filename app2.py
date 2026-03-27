import streamlit as st

# 1. アドバイスを計算する関数（あなたの書いたロジック）
def get_farming_advice(temp, humidity, ph):
    advice = []
    if temp > 30:
        advice.append("🌡️ 温度が高いので換気してください。")
    if ph < 6.0:
        advice.append("🧪 土壌が酸性です。pH調整を検討してください。")
    
    return advice if advice else ["✅ 現在の状態は良好です。"]

# 2. アプリの見た目（UI）を作る部分
st.title("🌱 農場管理アドバイザー")
st.write("現在の数値を入力すると、AIがアドバイスを表示します。")

# 入力欄（スライダー）を作る
temp = st.slider("温度 (°C)", 0, 40, 25)
humidity = st.slider("湿度 (%)", 0, 100, 50)
ph = st.slider("土壌 pH", 0.0, 14.0, 6.5)

# 3. ボタンを押したらアドバイスを表示
if st.button("アドバイスをもらう"):
    results = get_farming_advice(temp, humidity, ph)
    for res in results:
        st.info(res)