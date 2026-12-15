#Volatility Solver
import math
import matplotlib.pyplot as plt
import yfinance as yf
from datetime import datetime
import pandas as pd
from colorama import Fore, Back, Style
from colours import *
name = "Kavel"
RISK_FREE_RATE = 0.0472


def volatility_solver_purpose():
    print("=" * 125)
    print(Fore.BLUE + "The purpose of the Implied Volatility Solver is as follows:")
    print("=" * 125)
    print(Style.BRIGHT + ELECTRIC_MAGENTA + "1. " + Style.RESET_ALL + "Implied Volatility - The volatility required for the theoretical Black Scholes option price to equal its current market price.")
    print(Style.BRIGHT + ELECTRIC_MAGENTA + "2. " + Style.RESET_ALL + "Reverse Engineering - Unlike the standard Black Scholes model, which calculates an option price using known volatility, this solver works backwards using the observed market price.")
    print(Style.BRIGHT + ELECTRIC_MAGENTA + "3. " + Style.RESET_ALL + "Market Expectations - Implied volatility provides insight into the market's expectations of future price fluctuations.")
    print("")
    print("")


def volatility_solver_assumptions():
    print("=" * 125)
    print(Fore.BLUE + "Below are the Assumptions of the Implied Volatility Solver listed")
    print("=" * 125)
    print(Style.BRIGHT + ELECTRIC_MAGENTA + "1. " + Style.RESET_ALL + "European exercise style: Options can only be exercised on the exact expiration date, not before.")
    print(Style.BRIGHT + ELECTRIC_MAGENTA + "2. " + Style.RESET_ALL + "Constant volatility and interest rates: Volatility and the risk-free rate remain steady over the life of the option.")
    print(Style.BRIGHT + ELECTRIC_MAGENTA + "3. " + Style.RESET_ALL + "No dividends: The underlying stock does not pay out dividends during the option term.")
    print(Style.BRIGHT + ELECTRIC_MAGENTA + "4. " + Style.RESET_ALL + "Frictionless market: There are no transaction costs or taxes, and buying/selling fractional shares is allowed.")
    print(Style.BRIGHT + ELECTRIC_MAGENTA + "5. " + Style.RESET_ALL + "No arbitrage: The market operates without opportunities for risk-free profits under the model's assumptions.")
    print("")
    print("")


def volatility_solver_method():
    print("=" * 125)
    print(Fore.BLUE + "The Implied Volatility Solver uses the Bisection Method.")
    print("=" * 125)
    print(Style.BRIGHT + ELECTRIC_MAGENTA + "1. " + Style.RESET_ALL + "Initial Bounds - Establishes a lower and upper estimate for the possible implied volatility.")
    print(Style.BRIGHT + ELECTRIC_MAGENTA + "2. " + Style.RESET_ALL + "Midpoint Calculation - Calculates the midpoint between the two volatility estimates.")
    print(Style.BRIGHT + ELECTRIC_MAGENTA + "3. " + Style.RESET_ALL + "Theoretical Pricing - Substitutes the midpoint into the Black Scholes formula to calculate the theoretical option price.")
    print(Style.BRIGHT + ELECTRIC_MAGENTA + "4. " + Style.RESET_ALL + "Price Comparison - Compares the theoretical option price with the observed market price.")
    print(Style.BRIGHT + ELECTRIC_MAGENTA + "5. " + Style.RESET_ALL + "Interval Reduction - Narrows the volatility range depending on the difference between the two prices.")
    print(Style.BRIGHT + ELECTRIC_MAGENTA + "6. " + Style.RESET_ALL + "Convergence - Repeats the process until the difference between the theoretical and market prices falls within the specified tolerance.")
    print("")
    print("")


def volatility_solver_limitations():
    print("=" * 125)
    print(Fore.BLUE + "Below are the Limitations of the Implied Volatility Solver listed")
    print("=" * 125)
    print(Style.BRIGHT + ELECTRIC_MAGENTA + "1. " + Style.RESET_ALL + "Future Uncertainty - Implied volatility is an estimate derived from market prices and does not guarantee future volatility.")
    print(Style.BRIGHT + ELECTRIC_MAGENTA + "2. " + Style.RESET_ALL + "Market Conditions - Observed option prices may be affected by bid-ask spreads, liquidity and market fluctuations.")
    print(Style.BRIGHT + ELECTRIC_MAGENTA + "3. " + Style.RESET_ALL + "Model Assumptions - Actual financial markets may not satisfy all the assumptions of the Black Scholes model.")
    print(Style.BRIGHT + ELECTRIC_MAGENTA + "4. " + Style.RESET_ALL + "Volatility Variation - Implied volatility can differ across strike prices and expiration dates.")
    print(Style.BRIGHT + ELECTRIC_MAGENTA + "5. " + Style.RESET_ALL + "Dividend Exclusion - The solver does not account for dividends paid by the underlying stock.")
    print(Style.BRIGHT + ELECTRIC_MAGENTA + "6. " + Style.RESET_ALL + "Theoretical Bounds - Market prices outside the theoretical limits of the Black Scholes model cannot produce a valid implied volatility.")
    print("")
    print("")

def normal_distribution(x):
    return (1 + math.erf(x / math.sqrt(2))) / 2


def black_scholes_price(stock_price, strike_price, time_to_expiration, risk_free_rate, volatility, option_type):
    d1 = (math.log(stock_price / strike_price) + (risk_free_rate + volatility ** 2 / 2) * time_to_expiration) / (volatility * math.sqrt(time_to_expiration))
    d2 = d1 - volatility * math.sqrt(time_to_expiration)

    if option_type == "CALL":
        option_price = (stock_price * normal_distribution(d1) - strike_price * math.exp(-risk_free_rate * time_to_expiration) * normal_distribution(d2))
    elif option_type == "PUT":
        option_price = (
            strike_price * math.exp(-risk_free_rate * time_to_expiration) * normal_distribution(-d2) - stock_price * normal_distribution(-d1))
    else:
        raise ValueError("Option type must be CALL or PUT.")
    return option_price


def calculate_implied_volatility(stock_price, strike_price, time_to_expiration, risk_free_rate, market_option_price, option_type):
    if stock_price <= 0:
        raise ValueError("Stock price must be greater than zero.")
    if strike_price <= 0:
        raise ValueError("Strike price must be greater than zero.")
    if time_to_expiration <= 0:
        raise ValueError("Time to expiration must be greater than zero.")
    if market_option_price < 0:
        raise ValueError("Market option price cannot be negative.")
    option_type = option_type.upper()

    if option_type not in ["CALL", "PUT"]:
        raise ValueError("Option type must be CALL or PUT.")
    discounted_strike_price = strike_price * math.exp(-risk_free_rate * time_to_expiration)

    if option_type == "CALL":
        minimum_option_price = max(stock_price - discounted_strike_price, 0)
        maximum_option_price = stock_price

    else:
        minimum_option_price = max(discounted_strike_price - stock_price, 0)
        maximum_option_price = discounted_strike_price

    if market_option_price < minimum_option_price:
        raise ValueError("Market option price is below the theoretical minimum.")

    if market_option_price > maximum_option_price:
        raise ValueError("Market option price is above the theoretical maximum.")

    if market_option_price == minimum_option_price:
        raise ValueError("The market price is at the theoretical minimum, therefore strictly positive implied volatility may not exist.")

    lower_volatility = 0.00000000000001
    upper_volatility = 1.0

    while upper_volatility < 100:

        theoretical_price = black_scholes_price(stock_price, strike_price, time_to_expiration, risk_free_rate, upper_volatility, option_type)

        if theoretical_price >= market_option_price:
            break

        upper_volatility *= 2
    else:
        raise ValueError("Could not find a suitable volatility range.")

    #Bisection method
    price_tolerance = 0.000001

    for i in range(100):
        middle_volatility = (lower_volatility + upper_volatility) / 2
        theoretical_price = black_scholes_price(stock_price, strike_price, time_to_expiration, risk_free_rate, middle_volatility, option_type)
        price_difference = abs(theoretical_price - market_option_price)

        if price_difference < price_tolerance:
            return middle_volatility
        if theoretical_price < market_option_price:
            lower_volatility = middle_volatility
        else:
            upper_volatility = middle_volatility
    raise ValueError("The solver did not reach the required price tolerance.")


def get_valid_float(prompt, minimum=None, allow_equal=True):
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print(Fore.RED + "Please enter a valid number.")
            continue

        if minimum is not None:
            if allow_equal and value < minimum:
                print(Fore.RED + f"Please enter a value of at least {minimum}.")
                continue
            if not allow_equal and value <= minimum:
                print(Fore.RED + f"Please enter a value greater than {minimum}.")
                continue

        return value


def get_valid_option_type():
    while True:
        option_type = input("Enter the option type (CALL or PUT): ").upper().strip()
        if option_type in ["CALL", "PUT"]:
            return option_type
        print(Fore.RED + "Invalid option type. Please enter CALL or PUT.")

def get_stock_with_options():
    while True:
        symbol = input("Enter stock symbol: ").upper().strip()

        if not symbol:
            print(Fore.RED + "Please enter a stock symbol.")
            continue

        try:
            stock = yf.Ticker(symbol)
            expiration_dates = stock.options

            if not expiration_dates:
                print(Fore.RED + f"No options expiration dates were found for {symbol}. Please check the symbol and try again.")
                continue

            return symbol, stock, expiration_dates

        except Exception as error:
            print(Fore.RED + f"Unable to retrieve data for {symbol}: {error}")
            print("Please try another stock symbol.")


def get_valid_expiration_date(expiration_dates):
    while True:
        expiration_date = input("Enter an expiration date (eg. yyyy-mm-dd): ").strip()

        try:
            datetime.strptime(expiration_date, "%Y-%m-%d")
        except ValueError:
            print(Fore.RED + "Invalid date format. Please use yyyy-mm-dd (for example, 2027-01-15).")
            continue

        if expiration_date not in expiration_dates:
            print(Fore.RED + "That expiration date is not available. Please choose one from the list below:")
            for date in expiration_dates:
                print(date)
            continue

        if datetime.strptime(expiration_date, "%Y-%m-%d").date() <= datetime.now().date():
            print(Fore.RED + "That expiration date has already passed. Please choose a future expiration date.")
            continue

        return expiration_date

def manual_implied_volatility():
    try:
        stock_price = float(input("Enter the current stock price: "))
        strike_price = float(input("Enter the strike price: "))
        time_to_expiration = float(input("Enter the time to expiration in years: "))
        risk_free_rate = float(input("Enter the risk-free interest rate as a decimal (e.g. 0.33 for 33%): "))
        market_option_price = float(input("Enter the market option price: "))
        option_type = input("Enter the option type (CALL or PUT): ").upper()

        implied_volatility = calculate_implied_volatility(stock_price, strike_price, time_to_expiration, risk_free_rate, market_option_price, option_type)

        print("")
        print("=" * 125)
        print(Fore.BLUE + "IMPLIED VOLATILITY RESULTS")
        print("=" * 125)
        print(Style.BRIGHT + ELECTRIC_MAGENTA + "1. " + Style.RESET_ALL + f"Option Type: {option_type}")
        print(Style.BRIGHT + ELECTRIC_MAGENTA + "2. " + Style.RESET_ALL + f"Market Option Price: ${market_option_price:.2f}")
        print(Style.BRIGHT + ELECTRIC_MAGENTA + "3. " + Style.RESET_ALL + f"Implied Volatility: {implied_volatility:.2%}")
        print("")
        print("")

        volatilities = []
        option_prices = []

        for i in range(1, 101):
            simulated_volatility = i / 100
            theoretical_price = black_scholes_price(stock_price, strike_price, time_to_expiration, risk_free_rate, simulated_volatility, option_type)

            volatilities.append(simulated_volatility * 100)
            option_prices.append(theoretical_price)

        strike_prices = [80, 90, 100, 110, 120]
        market_option_prices = [22.50, 15.20, 10.45, 6.80, 4.10]
        implied_volatilities = []

        for i in range(len(strike_prices)):
            current_strike_price = strike_prices[i]
            current_market_price = market_option_prices[i]

            try:
                volatility = calculate_implied_volatility(stock_price, current_strike_price, time_to_expiration, risk_free_rate, current_market_price, option_type)
                implied_volatilities.append(volatility)

            except ValueError as error:
                print(Fore.RED +  f"Strike ${current_strike_price}: {error}")
                implied_volatilities.append(None)

        print("=" * 125)
        print(Fore.BLUE + "IMPLIED VOLATILITY BY STRIKE PRICE")
        print("=" * 125)

        for i in range(len(strike_prices)):
            if implied_volatilities[i] is not None:
                print(Style.BRIGHT + ELECTRIC_MAGENTA + f"{i + 1}. " + Style.RESET_ALL +
                      f"Strike Price: ${strike_prices[i]:.2f} | "
                      f"Implied Volatility: {implied_volatilities[i]:.2%}")
            else:
                print(Style.BRIGHT + ELECTRIC_MAGENTA + f"{i + 1}. " + Style.RESET_ALL +
                      f"Strike Price: ${strike_prices[i]:.2f} | No valid result")

        print("")
        print("")


        plt.figure()
        plt.plot(volatilities, option_prices, label="Black-Scholes Theoretical Price")
        plt.axhline(y=market_option_price, label="Market Option Price", linestyle="--")
        plt.axvline(x=implied_volatility * 100, label="Implied Volatility", linestyle=":")
        plt.scatter(implied_volatility * 100, market_option_price, color="red", s=100, label="Implied Volatility Point", zorder=5)

        plt.annotate(f"Implied Volatility: {implied_volatility:.2%}", (implied_volatility * 100, market_option_price), xytext=(15, 15), textcoords="offset points")

        plt.xlabel("Volatility (%)")
        plt.ylabel("Option Price ($)")
        plt.title("Implied Volatility and Option Price Relationship")
        plt.legend()
        plt.grid(True)
        plt.show()

        valid_strike_prices = []
        valid_implied_volatilities = []

        for i in range(len(strike_prices)):
            if implied_volatilities[i] is not None:
                valid_strike_prices.append(strike_prices[i])
                valid_implied_volatilities.append(implied_volatilities[i] * 100)

        plt.figure()
        plt.plot(valid_strike_prices, valid_implied_volatilities, marker="o", label="Implied Volatility")

        plt.xlabel("Strike Price ($)")
        plt.ylabel("Implied Volatility (%)")
        plt.title("Implied Volatility Smile")
        plt.legend()
        plt.grid(True)
        plt.show()

    except ValueError as error:
        print("")
        print("Unable to calculate implied volatility.")
        print(f"Reason: {error}")

def real_options_analysis():
    #using the real options values
    symbol, stock, expiration_dates = get_stock_with_options()
    risk_free_rate = RISK_FREE_RATE

    print("\nAVAILABLE EXPIRATION DATES")
    for date in expiration_dates:
        print(date)

    expiration_date = get_valid_expiration_date(expiration_dates)
    options_chain = stock.option_chain(expiration_date)

    calls = options_chain.calls
    puts = options_chain.puts

    call_strikes = calls["strike"]
    call_prices = calls["lastPrice"]
    put_prices = puts["lastPrice"]

    call_bid = calls["bid"]
    call_ask = calls["ask"]

    put_bid = puts["bid"]
    put_ask = puts["ask"]

    call_midpoint = (calls["bid"] + calls["ask"]) / 2
    put_midpoint = (puts["bid"] + puts["ask"]) / 2

    #add midpint to the calls and puts dataframes
    calls["midpoint"] = call_midpoint
    puts["midpoint"] = put_midpoint


    print(expiration_dates)
    print(calls)
    print(calls.head())
    print(puts)
    print(puts.head())
    print(calls.columns)
    print(call_strikes)
    print(call_prices)
    print(put_prices)
    print(call_midpoint.head())
    print(put_midpoint.head())

    print(calls[["strike", "bid", "ask", "midpoint"]].head())
    print(puts[["strike", "bid", "ask", "midpoint"]].head())

    stock_data = stock.history(period="5d")
    stock_price = stock_data["Close"].iloc[-1]
    print(stock_price)


    current_date = datetime.now().date()
    expiration_date = datetime.strptime(expiration_date, "%Y-%m-%d").date()

    days_to_expiration = (expiration_date - current_date).days
    time_to_expiration = days_to_expiration / 365

    calls = calls.dropna(subset=["bid", "ask", "strike"])
    puts = puts.dropna(subset=["bid", "ask", "strike"])

    calls = calls[(calls["bid"] > 0) & (calls["ask"] > 0) & (calls["ask"] >= calls["bid"])].copy()
    puts = puts[(puts["bid"] > 0) & (puts["ask"] > 0) & (puts["ask"] >= puts["bid"])].copy()

    calls["midpoint"] = (calls["bid"] + calls["ask"]) / 2
    puts["midpoint"] = (puts["bid"] + puts["ask"]) / 2

    print("Valid call contracts:", len(calls))
    print("Valid put contracts:", len(puts))


    print(calls[["strike", "bid", "ask", "midpoint"]].head())
    print(puts[["strike", "bid", "ask", "midpoint"]].head())


    if not calls.empty:

        first_call = calls.iloc[0]

        call_strike_price = float(first_call["strike"])
        call_market_option_price = float(first_call["midpoint"])

        try:
            call_implied_volatility = calculate_implied_volatility(stock_price, call_strike_price, time_to_expiration, risk_free_rate, call_market_option_price, "CALL")
            print("")
            print("FIRST CALL CONTRACT")
            print("-------------------")
            print(f"Strike Price: ${call_strike_price:.2f}")
            print(f"Market Price: ${call_market_option_price:.2f}")
            print(f"Implied Volatility: {call_implied_volatility:.2%}")

        except ValueError as error:
            print(Fore.RED + f"Could not calculate implied volatility: {error}")

    else:
        print(Fore.RED + "No valid call contracts available.")

    #calc contract for every call
    call_implied_volatilities = []

    for i, contract in calls.iterrows():

        call_strike_price = float(contract["strike"])
        call_market_option_price = float(contract["midpoint"])

        try:
            implied_volatility = calculate_implied_volatility(stock_price, call_strike_price, time_to_expiration, risk_free_rate, call_market_option_price, "CALL")

        except ValueError:
            implied_volatility = None
        call_implied_volatilities.append(implied_volatility)

    calls["calculated_implied_volatility"] = call_implied_volatilities
    print("")
    print("CALL IMPLIED VOLATILITIES")
    print("-------------------------")
    print(calls[["strike", "midpoint", "calculated_implied_volatility"]].head(10))


    #implied volatility for every put contract
    put_implied_volatilities = []

    for i, contract in puts.iterrows():

        put_strike_price = float(contract["strike"])
        put_market_option_price = float(contract["midpoint"])

        try:
            implied_volatility = calculate_implied_volatility(stock_price, put_strike_price, time_to_expiration, risk_free_rate, put_market_option_price, "PUT")

        except ValueError:
            implied_volatility = None

        put_implied_volatilities.append(implied_volatility)

    puts["calculated_implied_volatility"] = put_implied_volatilities

    print("")
    print("PUT IMPLIED VOLATILITIES")
    print("------------------------")
    print(puts[["strike", "midpoint", "calculated_implied_volatility"]].head(10))


    # Prepare contracts for plotting
    calls_plot = calls.dropna(subset=["calculated_implied_volatility"]).copy()
    puts_plot = puts.dropna(subset=["calculated_implied_volatility"]).copy()


    # Sort contracts by strike price
    calls_plot = calls_plot.sort_values("strike")
    puts_plot = puts_plot.sort_values("strike")
    # Plot implied volatility smile
    plt.figure(figsize=(12, 7))
    if not calls_plot.empty:
        plt.plot(calls_plot["strike"], calls_plot["calculated_implied_volatility"] * 100, marker="o", label="Call Implied Volatility")

    # Plot put implied volatility
    if not puts_plot.empty:
        plt.plot(puts_plot["strike"], puts_plot["calculated_implied_volatility"] * 100, marker="o", label="Put Implied Volatility")

    plt.xlabel("Strike Price ($)")
    plt.ylabel("Implied Volatility (%)")
    plt.title(f"Implied Volatility Smile/Skew - {symbol} - {expiration_date}")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


def real_options_surface():
    #REAL OPTIONS IMPLIED VOLATILITY SURFACE
    symbol, stock, expiration_dates = get_stock_with_options()

    print("\nAVAILABLE EXPIRATION DATES")
    for date in expiration_dates:
        print(date)

    selected_expirations = expiration_dates[:8]
    print("\nSelected expiration dates:")
    print(selected_expirations)

    stock_data = stock.history(period="5d")
    stock_price = stock_data["Close"].iloc[-1]
    risk_free_rate = 0.0472
    implied_volatility_data = []

    for expiration in selected_expirations:
        print(f"\nAnalysing expiration: {expiration}")
        expiration_date = datetime.strptime(expiration, "%Y-%m-%d").date()
        current_date = datetime.now().date()

        days_to_expiration = (expiration_date - current_date).days
        if days_to_expiration <= 0:
            continue
        time_to_expiration = days_to_expiration / 365
        options_chain = stock.option_chain(expiration)

        calls = options_chain.calls.copy()
        puts = options_chain.puts.copy()

        calls = calls.dropna(subset=["bid", "ask", "strike"])
        puts = puts.dropna(subset=["bid", "ask", "strike"])

        calls = calls[(calls["bid"] > 0) & (calls["ask"] > 0) & (calls["ask"] >= calls["bid"])].copy()
        puts = puts[(puts["bid"] > 0) & (puts["ask"] > 0) & (puts["ask"] >= puts["bid"])].copy()

        calls["midpoint"] = (calls["bid"] + calls["ask"]) / 2
        puts["midpoint"] = (puts["bid"] + puts["ask"]) / 2

        #calculate implied volatility for calls
        for index, contract in calls.iterrows():

            strike_price = float(contract["strike"])
            market_option_price = float(contract["midpoint"])

            try:
                implied_volatility = calculate_implied_volatility(stock_price, strike_price, time_to_expiration, risk_free_rate, market_option_price, "CALL")
                implied_volatility_data.append({"Expiration": expiration, "Days to Expiration": days_to_expiration, "Strike": strike_price, "Option Type": "CALL",  "Implied Volatility": implied_volatility})

            except ValueError:
                continue

        for index, contract in puts.iterrows():
            strike_price = float(contract["strike"])
            market_option_price = float(contract["midpoint"])
            try:
                implied_volatility = calculate_implied_volatility(stock_price, strike_price, time_to_expiration, risk_free_rate, market_option_price, "PUT")

                implied_volatility_data.append({"Expiration": expiration, "Days to Expiration": days_to_expiration, "Strike": strike_price, "Option Type": "PUT", "Implied Volatility": implied_volatility})

            except ValueError:
                continue

    implied_volatility_surface = pd.DataFrame(implied_volatility_data)
    print("\nIMPLIED VOLATILITY SURFACE DATA")
    print(implied_volatility_surface.head(20))
    print("\nTotal contracts analysed:", len(implied_volatility_surface))

    if not implied_volatility_surface.empty:
        surface_data = implied_volatility_surface.groupby(["Days to Expiration", "Strike"])["Implied Volatility"].mean().reset_index()
        if len(surface_data) >= 10:
            figure = plt.figure(figsize=(12, 8))
            axis = figure.add_subplot(111, projection="3d")
            surface = axis.plot_trisurf(surface_data["Strike"], surface_data["Days to Expiration"], surface_data["Implied Volatility"] * 100, cmap="viridis", edgecolor="none")

            axis.set_xlabel("Strike Price ($)")
            axis.set_ylabel("Days to Expiration")
            axis.set_zlabel("Implied Volatility (%)")
            axis.set_title(f"Implied Volatility Surface - {symbol}")

            figure.colorbar(surface, ax=axis, label="Implied Volatility (%)", shrink=0.6)
            plt.tight_layout()
            plt.show()

        else:
            print(Fore.RED + "Not enough valid contracts to create the 3D surface.")
    else:
        print(Fore.RED + "No valid implied volatility data was collected.")

    # Continue with IV comparisons only when valid contracts remain.
    if not implied_volatility_surface.empty:
        original_contract_count = len(implied_volatility_surface)

        implied_volatility_surface = implied_volatility_surface[
            (implied_volatility_surface["Implied Volatility"] > 0) &
            (implied_volatility_surface["Implied Volatility"] <= 2.0)
        ].copy()


        filtered_contract_count = len(implied_volatility_surface)

        if implied_volatility_surface.empty:
            print(Fore.RED + "No contracts remain after filtering the implied volatility outliers.")
            return

        removed_contracts = original_contract_count - filtered_contract_count

        print("\nIV OUTLIER FILTER")
        print("Original contracts:", original_contract_count)
        print("Removed contracts:", removed_contracts)
        print("Remaining contracts:", filtered_contract_count)

        surface_data = implied_volatility_surface.groupby(["Days to Expiration", "Strike"])["Implied Volatility"].mean().reset_index()


        # CALL AND PUT IV COMPARISON
        iv_comparison = implied_volatility_surface.pivot_table(index=["Days to Expiration", "Strike"], columns="Option Type", values="Implied Volatility")
        print("\nCALL AND PUT IV COMPARISON")
        print(iv_comparison.head(20))

        # CALL AND PUT IV SPREAD
        if "PUT" not in iv_comparison.columns or "CALL" not in iv_comparison.columns:
            print(Fore.RED + "Both call and put IV data are required to calculate the IV spread.")
            return
        iv_comparison["IV Spread"] = iv_comparison["PUT"] - iv_comparison["CALL"]
        iv_comparison["IV Spread (%)"] = iv_comparison["IV Spread"] * 100
        print("\nCALL AND PUT IV SPREAD")
        print(iv_comparison.head(20))


        # RANKING IV SPREADS
        put_dominance = iv_comparison.sort_values("IV Spread (%)", ascending=False)

        print("\nHIGHEST PUT-CALL IV SPREADS")
        print(put_dominance.head(10))
        print("\nHIGHEST CALL IV SPREADS")
        print(put_dominance.tail(10))


        # PREPARING IV SPREAD GRAPH DATA
        iv_spread_data = iv_comparison.reset_index()
        iv_spread_data = iv_spread_data.dropna(subset=["IV Spread (%)"])
        iv_spread_data = iv_spread_data.sort_values("Strike")

        if iv_spread_data.empty:
            print(Fore.RED + "There are no matching call-put contracts to plot.")
            return

        plt.figure(figsize=(12, 7))

        for days, expiration_group in iv_spread_data.groupby("Days to Expiration"):

            plt.plot(expiration_group["Strike"], expiration_group["IV Spread (%)"], marker="o", label=f"{days} Days")

        plt.axhline(y=0, linestyle="--")
        plt.xlabel("Strike Price ($)")
        plt.ylabel("PUT - CALL IV Spread (Percentage Points)")
        plt.title(f"Call-Put IV Spread Analysis - {symbol}")

        plt.legend(title="Expiration")
        plt.grid(True)

        plt.tight_layout()
        plt.show()


        # CALL-PUT IV SPREAD HEATMAP
        iv_heatmap_data = iv_spread_data.pivot_table(index="Days to Expiration", columns="Strike",values="IV Spread (%)")

        plt.figure(figsize=(14, 8))

        spread_limit = iv_heatmap_data.abs().max().max()

        heatmap = plt.imshow(iv_heatmap_data, aspect="auto", origin="lower", cmap="RdYlGn", interpolation="nearest", vmin=-spread_limit, vmax=spread_limit)

        plt.colorbar(heatmap, label="PUT - CALL IV Spread (%)")
        plt.xlabel("Strike Price ($)")
        plt.ylabel("Days to Expiration")

        plt.title(f"Call-Put IV Spread Heatmap - {symbol}")
        plt.xticks(range(len(iv_heatmap_data.columns)), iv_heatmap_data.columns, rotation=45 )
        plt.yticks(range(len(iv_heatmap_data.index)), iv_heatmap_data.index)

        plt.tight_layout()
        plt.show()


def branch_implied_volatility():
    while True:
        print("=" * 125)
        print(shimmer(f"Welcome to the Implied Volatility Solver {name}!", (184, 134, 11), (255, 250, 205)))
        print("=" * 125)
        print(Style.BRIGHT + ELECTRIC_MAGENTA + "1. " + Style.RESET_ALL + "What are the assumptions of the Implied Volatility Solver?")
        print(Style.BRIGHT + ELECTRIC_MAGENTA + "2. " + Style.RESET_ALL + "What is the purpose of the Implied Volatility Solver?")
        print(Style.BRIGHT + ELECTRIC_MAGENTA + "3. " + Style.RESET_ALL + "What method is used to calculate Implied Volatility?")
        print(Style.BRIGHT + ELECTRIC_MAGENTA + "4. " + Style.RESET_ALL + "What are the limitations of Implied Volatility?")
        print(Style.BRIGHT + ELECTRIC_MAGENTA + "5. " + Style.RESET_ALL + "Calculate Implied Volatility manually")
        print(Style.BRIGHT + ELECTRIC_MAGENTA + "6. " + Style.RESET_ALL + "Real Options Chain Analysis")
        print(Style.BRIGHT + ELECTRIC_MAGENTA + "7. " + Style.RESET_ALL + "Real Implied Volatility Surface and IV Spread Analysis")
        print(Style.BRIGHT + ELECTRIC_MAGENTA + "8. " + Style.RESET_ALL + "Return to the Main Menu")

        option = input(Fore.GREEN + f"Please select your preferred option {name}: ")
        print("\n")

        if option == "1":
            volatility_solver_assumptions()
        elif option == "2":
            volatility_solver_purpose()
        elif option == "3":
            volatility_solver_method()
        elif option == "4":
            volatility_solver_limitations()
        elif option == "5":
            manual_implied_volatility()
        elif option == "6":
            real_options_analysis()
        elif option == "7":
            real_options_surface()
        elif option == "8":
            return
        else:
            print(Fore.RED + "Invalid option. Please select a valid option.")


if __name__ == "__main__":
    branch_implied_volatility()
