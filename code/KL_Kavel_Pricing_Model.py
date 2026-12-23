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
        midpoint = (highest_price + lowest_price) / 2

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



def kl_kavel_intraday_data():

    kl_stock = input("What stock would you like to analyse? ").upper().strip()

    try:
        stock = yf.Ticker(kl_stock)
        end_date = pd.Timestamp.now(tz="America/New_York")
        start_date = end_date - pd.Timedelta(days=30)

        all_data = []

        current_start = start_date

        while current_start < end_date:

            current_end = min(current_start + pd.Timedelta(days=7), end_date)

            print(f"\nRetrieving data from {current_start} to {current_end}")

            intraday_data = stock.history(
                start=current_start,
                end=current_end,
                interval="1m",
                prepost=False,
                auto_adjust=False
            )

            if not intraday_data.empty:
                all_data.append(intraday_data)

            current_start = current_end

        if not all_data:
            print("No intraday data found.")
            return

        intraday_data = pd.concat(all_data)

        intraday_data = intraday_data[
            ~intraday_data.index.duplicated(keep="first")
        ]

        intraday_data = intraday_data.sort_index()

        intraday_data = intraday_data.dropna(
            subset=["Open", "High", "Low", "Close"]
        )

        print("\n" + "=" * 125)
        print(f"KL KAVEL INTRADAY ANALYSIS: {kl_stock}")
        print("=" * 125)

        print(f"Total observations: {len(intraday_data)}")
        print(f"Trading sessions: {intraday_data.index.normalize().nunique()}")

        print("\nLATEST AVAILABLE DATA")
        print(intraday_data.tail(10))

        return intraday_data

    except Exception as e:
        print(f"Could not retrieve stock data: {e}")
        return





def kl_live_stock_data():
    try:
        while True:
            kl_stock = input("What stock would you like to monitor? ").upper().strip()
            if not kl_stock:
                print("Ticker cannot be empty. Please try again.")
                continue

            stock = yf.Ticker(kl_stock)

            try:
                live_data = stock.history(period="1d", interval="1m")
                if live_data.empty:
                    print(f"No data found for '{kl_stock}' (invalid ticker or market closed). Please enter another ticker.")
                    continue
            except Exception as e:
                print(f"Could not connect or fetch '{kl_stock}' ({e}). Please try again.")
                continue

            print(f"Starting live monitoring for {kl_stock}...")
            print("Press CTRL + C to stop monitoring.")

            while True:
                try:
                    live_data = stock.history(period="1d", interval="1m")

                    if not live_data.empty:
                        current_price = live_data["Close"].iloc[-1]
                        latest_time = live_data.index[-1]

                        print(f"Stock: {kl_stock}")
                        print(f"Latest Available Price: ${current_price:.2f}")
                        print(f"Last Recorded Time: {latest_time}")
                    else:
                        print(f"No new data for {kl_stock}. Retrying in 60 seconds...\n")

                except Exception as e:
                    print(f"Temporary connection error: {e}. Retrying in 60 seconds...\n")

                time.sleep(60)

    except KeyboardInterrupt:
        print("Live monitoring stopped.")



def kl_kavel_intraday_statistics():

    intraday_data = kl_kavel_intraday_data()
    if intraday_data is None or intraday_data.empty:
        print("No data available for statistical analysis.")
        return

    price_columns = ["Open", "High", "Low", "Close"]

    statistics = {}

    for price_column in price_columns:

        grouped_data = intraday_data.groupby(intraday_data.index.strftime("%H:%M"))[price_column]

        statistics[price_column] = pd.DataFrame({
            "Mean": grouped_data.mean(),
            "Median": grouped_data.median(),
            "Q1": grouped_data.quantile(0.25),
            "Q2": grouped_data.quantile(0.50),
            "Q3": grouped_data.quantile(0.75),
            "Highest": grouped_data.max(),
            "Lowest": grouped_data.min(),
        })

        statistics[price_column]["Midpoint"] = (statistics[price_column]["Highest"] + statistics[price_column]["Lowest"]) / 2

    print("=" * 125)
    print("KL KAVEL PRICING MODEL - STATISTICAL ANALYSIS")
    print("=" * 125)

    for price_column in price_columns:

        print(f"{price_column.upper()} PRICE STATISTICS")
        print("-" * 125)

        print(statistics[price_column].round(2).head(15))

    return statistics


kl_kavel_intraday_statistics()