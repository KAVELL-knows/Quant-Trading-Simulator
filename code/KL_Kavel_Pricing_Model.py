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


    # DAILY PRICE MOVEMENT ANALYSIS
    print("\n" + "=" * 100)
    print(f"KL KAVEL DAILY PRICE MOVEMENT ANALYSIS: {kl_stock}")
    print("=" * 100)

    daily_data["Previous Close"] = daily_data["Close"].shift(1)
    daily_data["Opening Gap %"] = ((daily_data["Open"] - daily_data["Previous Close"]) / daily_data["Previous Close"]) * 100
    daily_data["Daily Movement $"] = daily_data["Close"] - daily_data["Open"]
    daily_data["Daily Movement %"] = ((daily_data["Close"] - daily_data["Open"]) / daily_data["Open"]) * 100

    daily_data["Daily Range $"] = daily_data["High"] - daily_data["Low"]
    daily_data["Daily Range %"] = ((daily_data["High"] - daily_data["Low"]) / daily_data["Open"]) * 100

    daily_data["Opening Direction"] = "Unchanged"
    daily_data.loc[daily_data["Opening Gap %"] > 0, "Opening Direction"] = "Green"
    daily_data.loc[daily_data["Opening Gap %"] < 0, "Opening Direction"] = "Red"

    daily_data["Closing Direction"] = "Unchanged"
    daily_data.loc[daily_data["Daily Movement %"] > 0, "Closing Direction"] = "Green"
    daily_data.loc[daily_data["Daily Movement %"] < 0, "Closing Direction"] = "Red"


    opening_green = (daily_data["Opening Direction"] == "Green").sum()
    opening_red = (daily_data["Opening Direction"] == "Red").sum()

    closing_green = (daily_data["Closing Direction"] == "Green").sum()
    closing_red = (daily_data["Closing Direction"] == "Red").sum()

    green_to_green = ((daily_data["Opening Direction"] == "Green") & (daily_data["Closing Direction"] == "Green")).sum()
    green_to_red = ((daily_data["Opening Direction"] == "Green") & (daily_data["Closing Direction"] == "Red")).sum()

    red_to_green = ((daily_data["Opening Direction"] == "Red") &(daily_data["Closing Direction"] == "Green")).sum()
    red_to_red = ((daily_data["Opening Direction"] == "Red") & (daily_data["Closing Direction"] == "Red")).sum()

    # Display daily movement statistics
    print("\nOPENING PRICE STATISTICS")
    print("-" * 100)

    print(f"Opening Green Days : {opening_green}")
    print(f"Opening Red Days   : {opening_red}")

    print("\nCLOSING PRICE STATISTICS (COMPARED TO OPEN)")
    print("-" * 100)

    print(f"Finished Green : {closing_green}")
    print(f"Finished Red   : {closing_red}")

    print("\nOPENING DIRECTION VS CLOSING DIRECTION")
    print("-" * 100)

    print(f"Opened Green -> Finished Green : {green_to_green}")
    print(f"Opened Green -> Finished Red   : {green_to_red}")
    print(f"Opened Red   -> Finished Green : {red_to_green}")
    print(f"Opened Red   -> Finished Red   : {red_to_red}")

    print("\nAVERAGE DAILY PRICE MOVEMENTS")
    print("-" * 100)

    print(f"Average Opening Gap: {daily_data['Opening Gap %'].mean():.2f}%")
    print(f"Average Daily Movement: {daily_data['Daily Movement %'].mean():.2f}%")
    print(f"Average Dollar Movement: ${daily_data['Daily Movement $'].mean():.2f}")
    print(f"Average Daily Trading Range: ${daily_data['Daily Range $'].mean():.2f}")

    # Display individual trading day results

    print("\nINDIVIDUAL DAILY MOVEMENT BREAKDOWN")
    print("-" * 100)

    print(daily_data[
        [
            "Previous Close",
            "Open",
            "High",
            "Low",
            "Close",
            "Opening Gap %",
            "Daily Movement $",
            "Daily Movement %",
            "Closing Direction"
        ]
    ].round(2).to_string())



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
        "Mean %": grouped.mean(),
        "Median %": grouped.median(),
        "Q1 %": grouped.quantile(0.25),
        "Q3 %": grouped.quantile(0.75),
        "Max %": grouped.max(),
        "Min %": grouped.min(),
    })

    intraday_stats["Midpoint %"] = (intraday_stats["Max %"] + intraday_stats["Min %"]) / 2

    print(intraday_stats.round(2).head(15))

    # RISK MANAGEMENT SECTION

    print("\n" + "=" * 100)
    print(f"KL KAVEL RISK MANAGEMENT: {kl_stock}")
    print("=" * 100)

    while True:
        try:
            purchase_price = float(input("What price did you purchase each share at? $"))

            if purchase_price <= 0:
                print("Purchase price must be greater than zero.")
                continue

            break

        except ValueError:
            print("Please enter a valid numerical price.")

    while True:
        try:
            number_of_shares = int(input("How many shares did you purchase? "))

            if number_of_shares <= 0:
                print("Please enter a valid whole number.")
                continue

            break

        except ValueError:
            print("Please enter a valid whole number.")

    total_investment = purchase_price * number_of_shares

    while True:
        try:
            maximum_loss = float(input("How much money are you willing to lose? $"))

            if maximum_loss <= 0 or maximum_loss >= total_investment:
                print("Loss must be greater than zero and less than your investment.")
                continue

            break

        except ValueError:
            print("Please enter a valid numerical amount.")

    # CALCULATE RISK METRICS
    loss_per_share = maximum_loss / number_of_shares
    stop_loss_price = purchase_price - loss_per_share
    stop_loss_percentage = (maximum_loss / total_investment) * 100

    print("\n" + "=" * 100)
    print("KL KAVEL POSITION RISK ANALYSIS")
    print("=" * 100)

    print(f"Purchase Price          : ${purchase_price:.2f}")
    print(f"Number of Shares        : {number_of_shares}")
    print(f"Total Investment        : ${total_investment:.2f}")
    print(f"Maximum Acceptable Loss : ${maximum_loss:.2f}")
    print(f"Loss Per Share          : ${loss_per_share:.2f}")
    print(f"Stop-Loss Price         : ${stop_loss_price:.2f}")
    print(f"Stop-Loss Percentage    : {stop_loss_percentage:.2f}%")
    print("=" * 100)

    # LIVE MONITORING SECTION
    print("\n" + "=" * 100)
    print(f"STARTING LIVE MONITORING FOR {kl_stock} (Press CTRL + C to stop)")
    print(f"YOUR STOP-LOSS PRICE: ${stop_loss_price:.2f}")
    print("=" * 100)

    try:
        while True:
            try:
                live_data = stock.history(period="1d", interval="1m")

                if not live_data.empty:
                    current_price = live_data["Close"].iloc[-1]
                    latest_time = live_data.index[-1]

                    print(f"[{latest_time}] {kl_stock} Latest Price: ${current_price:.2f}")

                    # CHECK STOP-LOSS THRESHOLD
                    if current_price <= stop_loss_price:
                        current_loss = (purchase_price - current_price) * number_of_shares

                        print("\n" + "!" * 100)
                        print("KL KAVEL STOP-LOSS ALERT!")
                        print("!" * 100)

                        print(f"Stock: {kl_stock}")
                        print(f"Current Price: ${current_price:.2f}")
                        print(f"Stop-Loss Price: ${stop_loss_price:.2f}")
                        print(f"Current Position Loss: ${current_loss:.2f}")
                        print(f"Maximum Acceptable Loss: ${maximum_loss:.2f}")

                        print("Your stop-loss threshold has been reached.")
                        print("Review your position and consider exiting.")

                        print("!" * 100)

                        break

                else:
                    print(f"No new data for {kl_stock}. Retrying in 60 seconds...")

            except Exception as e:
                print(f"Temporary connection error: {e}. Retrying in 60 seconds...")

            time.sleep(60)

    except KeyboardInterrupt:
        print("Live monitoring stopped.")


kl_kavel_calc()








#CCC '19 J1 - Winning Score

a1 = int(input())
a2 = int(input())
a3 = int(input())
b1 = int(input())
b2 = int(input())
b3 = int(input())

apples = (a1 * 3) + (a2 * 2) + a3
bananas = (b1 * 3) + (b2 * 2) + b3

if apples > bananas:
    print("A")
elif bananas > apples:
    print("B")
else:
    print("T")

