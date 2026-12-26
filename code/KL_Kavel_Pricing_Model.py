#This is my very own pricing model that I created
import math
import matplotlib.pyplot as plt
from os import name
import sympy as sp
import colorama
from colorama import Fore, Back, Style
from colours import *
name = "Kavel"
import pandas as pd
import os
import yfinance as yf
import time


def Kl_pricing_model_assumptions():
    print("=" * 125)    
    print(Fore.BLUE + "Below are the Assumptions of the KL Kavel Pricing Model")
    print("=" * 125)    
    print("The date utilized assumes that stock will not split")
    print("The KL pricing model assumes that a stock will not crash")
    print("The KL pircing model assumes optimal market conditions")

def limitations_of_kl():
    print("=" * 125)    
    print(Fore.BLUE + "Below are the Assumptions of the KL Kavel Pricing Model")
    print("=" * 125)   
    print("Market Conditions are not optimal")
    print("Dramatic news may influence the market")


def how_the_kl_works():
    print("=" * 125)    
    print(Fore.BLUE + "How does the KL Kavel Pricing Model actually work?")
    print("=" * 125)
    print("Input how far back you want to track the data from, it finds the highest, lowest, q1,q2 and q3 and those lines are drawn")
    print("we are checking the frequnecy at which the price was currenly at this this time as well and what i did up or down")
    print("We are finding the probability that it will move up and trying to get it in low")
    print("look for reversals on the candel sticks")


def kl_kavel_calc():
    while True:
        kl_stock = input("What stock would you like to analyse and monitor? ").upper().strip()
        if not kl_stock:
            print("Ticker cannot be empty. Please try again.")
            continue

        stock = yf.Ticker(kl_stock)
        intraday_data = stock.history(period="30d", interval="5m", prepost=False, auto_adjust=False)

        if intraday_data.empty:
            print(f"No data found for {kl_stock}. Check the ticker symbol and try again.")
            continue
        break

    intraday_data = intraday_data[~intraday_data.index.duplicated(keep="first")]
    intraday_data = intraday_data.sort_index()
    intraday_data = intraday_data.dropna(subset=["Open", "High", "Low", "Close"])

    
    intraday_data["Session_Date"] = intraday_data.index.date
    daily_open = intraday_data.groupby("Session_Date")["Open"].transform("first")

    for col in ["Open", "High", "Low", "Close"]:
        intraday_data[f"{col}_Pct"] = ((intraday_data[col] - daily_open) / daily_open) * 100

    daily_data = stock.history(period="30d", interval="1d", auto_adjust=False)
    highest_price = daily_data["High"].max()
    lowest_price = daily_data["Low"].min()
    midpoint = (highest_price + lowest_price) / 2
    q1 = daily_data["Close"].quantile(0.25)
    q2 = daily_data["Close"].quantile(0.50)
    q3 = daily_data["Close"].quantile(0.75)
    mean_price = daily_data["Close"].mean()

    print("\n" + "=" * 100)
    print(f"KL KAVEL 30-DAY SUMMARY: {kl_stock} ({len(daily_data)} Trading Days | {len(intraday_data)} 5-Min Bars)")
    print("=" * 100)
    print(f"Highest Price : ${highest_price:.2f}")
    print(f"Q3 (75%)      : ${q3:.2f}")
    print(f"Median (Q2)   : ${q2:.2f}")
    print(f"Mean Close    : ${mean_price:.2f}")
    print(f"Midpoint      : ${midpoint:.2f}")
    print(f"Q1 (25%)      : ${q1:.2f}")
    print(f"Lowest Price  : ${lowest_price:.2f}")


    print("\n" + "=" * 100)
    print("KL KAVEL INTRADAY TIME-OF-DAY STATISTICS (% CHANGE FROM DAILY OPEN)")
    print("=" * 100)

    grouped = intraday_data.groupby(intraday_data.index.strftime("%H:%M"))["Close_Pct"]
    intraday_stats = pd.DataFrame({
        "Mean_%": grouped.mean(),
        "Median_%": grouped.median(),
        "Q1_%": grouped.quantile(0.25),
        "Q3_%": grouped.quantile(0.75),
        "Max_%": grouped.max(),
        "Min_%": grouped.min(),
    })

    intraday_stats["Midpoint_%"] = (intraday_stats["Max_%"] + intraday_stats["Min_%"]) / 2
    print(intraday_stats.round(2).head(15))

    print("\n" + "=" * 100)
    print(f"STARTING LIVE MONITORING FOR {kl_stock} (Press CTRL + C to stop)")
    print("=" * 100)

    try:
        while True:
            try:
                live_data = stock.history(period="1d", interval="1m")
                if not live_data.empty:
                    current_price = live_data["Close"].iloc[-1]
                    latest_time = live_data.index[-1]
                    print(f"[{latest_time}] {kl_stock} Latest Price: ${current_price:.2f}")
                else:
                    print(f"No new data for {kl_stock}. Retrying in 60 seconds...")
            except Exception as e:
                print(f"Temporary connection error: {e}. Retrying in 60 seconds...")
            time.sleep(60)
    except KeyboardInterrupt:
        print("\nLive monitoring stopped.")


kl_kavel_calc()


stock = 0
kl_stock = 7
try:
        while True:
            try:
                live_data = stock.history(period="1d", interval="1m")
                if not live_data.empty:
                    current_price = live_data["Close"].iloc[-1]
                    latest_time = live_data.index[-1]
                    print(f"[{latest_time}] {kl_stock} Latest Price: ${current_price:.2f}")
                else:
                    print(f"No new data for {kl_stock}. Retrying in 60 seconds...")
            except Exception as e:
                print(f"Temporary connection error: {e}. Retrying in 60 seconds...")
            time.sleep(60)
except KeyboardInterrupt:
        print("Live monitoring stopped.")


#risk section 

risk_percent = input("How much money are you willing to lose?")

