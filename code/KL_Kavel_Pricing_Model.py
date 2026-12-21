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
    kl_stock = input("What stock would you like to trade? ").upper().strip()
    kl_days = int(input("How many trading days back do you want to utilize data from? (2 - 4 weeks is ideal): "))

    file_path = os.path.join("saved_data", f"{kl_stock}.csv")

    if os.path.exists(file_path):
        stock_data = pd.read_csv(file_path)
        stock_data["Date"] = pd.to_datetime(stock_data["Date"])
        stock_data = stock_data.sort_values("Date")

        recent_data = stock_data.tail(kl_days)

        highest_price = recent_data["High"].max()
        lowest_price = recent_data["Low"].min()

        q1 = recent_data["Close"].quantile(0.25)
        q2 = recent_data["Close"].quantile(0.50)
        q3 = recent_data["Close"].quantile(0.75)

        mean_price = recent_data["Close"].mean()

        print(f"\nStock: {kl_stock}")
        print(f"Trading Days Analysed: {len(recent_data)}")
        print("\nPRICE DISTRIBUTION")
        print(f"Highest Price: ${highest_price:.2f}")
        print(f"Q1: ${q1:.2f}")
        print(f"Q2: ${q2:.2f}")
        print(f"Q3: ${q3:.2f}")
        print(f"Lowest Price: ${lowest_price:.2f}")
        print(f"Mean: ${mean_price:.2f}")
    else:
        print("Stock data not found. Please check the ticker symbol.")

def kl_live_stock_data():
    kl_stock = input("What stock would you like to monitor? ").upper().strip()
    stock = yf.Ticker(kl_stock)

    print(f"Starting live monitoring for {kl_stock}...")
    print("Press CTRL + C to stop monitoring.")
    
    try:
        while True:
            live_data = stock.history(period="1d", interval="1m")

            if not live_data.empty:
                current_price = live_data["Close"].iloc[-1]
                latest_time = live_data.index[-1]

                print(f"Stock: {kl_stock}")
                print(f"Latest Available Price: ${current_price:.2f}")
                print(f"Last Recorded Time: {latest_time}")

            time.sleep(60)

    except KeyboardInterrupt:
        print("Live monitoring stopped.")























def kl_live_stock_data():

    kl_stock = input("\nWhat stock would you like to monitor? ").upper().strip()

    stock = yf.Ticker(kl_stock)

    print(f"\nStarting live monitoring for {kl_stock}...")
    print("Press CTRL + C to stop monitoring.")
    
    try:
        while True:

            live_data = stock.history(period="1d", interval="1m")

            if not live_data.empty:

                current_price = live_data["Close"].iloc[-1]
                latest_time = live_data.index[-1]

                print(f"\nStock: {kl_stock}")
                print(f"Latest Available Price: ${current_price:.2f}")
                print(f"Last Recorded Time: {latest_time}")

            else:
                print("No intraday data currently available.")

            time.sleep(60)

    except KeyboardInterrupt:
        print("\nLive monitoring stopped.")
