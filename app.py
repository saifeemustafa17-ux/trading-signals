import streamlit as st
import yfinance as yf
import pandas_ta as ta
import time

st.set_page_config(layout="wide")

symbols = {
    "GOLD": "GC=F",
    "SILVER": "SI=F",
    "NIFTY": "^NSEI",
    "BANKNIFTY": "^NSEBANK",
    "SENSEX": "^BSESN"
}


def get_data(ticker):
    df = yf.Ticker(ticker).history(period="3mo", interval="15m")
    df["ema20"] = ta.ema(df.Close, 20)
    df["rsi"] = ta.rsi(df.Close, 14)
    return df.dropna()


def signal(df):
    last = df.iloc[-1]
    price = last.Close

    if price > last.ema20 and last.rsi > 55:
        side = "BUY"
    elif price < last.ema20 and last.rsi < 45:
        side = "SELL"
    else:
        side = "HOLD"

    sl = round(price * 0.99, 2)
    target = round(price * 1.02, 2)

    return side, price, sl, target


st.title("📈 Live Trading Signals Dashboard")

cols = st.columns(len(symbols))

for i, (name, ticker) in enumerate(symbols.items()):
    df = get_data(ticker)
    side, price, sl, target = signal(df)

    with cols[i]:
        st.metric(name, round(price, 2))
        st.write(f"Signal: **{side}**")
        st.write(f"Entry: {round(price,2)}")
        st.write(f"Stoploss: {sl}")
        st.write(f"Target: {target}")
        st.line_chart(df.Close.tail(120))


# auto refresh every 60 sec
time.sleep(300)
st.experimental_rerun()


