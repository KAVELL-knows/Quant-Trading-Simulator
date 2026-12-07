Project title: Quant Trading Simulator
Your name: Kavel Lalla
GitHub username: KAVELL-knows

edX username: kavel_lalla2
City and country: Trinidad and Tobago
Recording date: December 6, 2026


# Quantitative Trading Simulator

The Quantitative Trading Simulator is a Python-based financial modelling and quantitative trading application developed over approximately 146 days. The project explores the intersection of computer science, mathematics, statistics, and financial markets by implementing various quantitative finance models, portfolio management tools, statistical techniques, and options pricing algorithms.

The original motivation for this project came from my experience participating in the 2024 WizdomCRM Virtual Stock Market Game, where I developed an interest in financial markets, investment strategies, and quantitative analysis. I wanted to move beyond simply buying and selling stocks and develop a program that could analyse financial data, evaluate investment risk, model derivatives, and explore mathematical approaches to trading.

The application uses historical market data from Yahoo Finance through the `yfinance` library, allowing it to retrieve information on more than 100 stocks and analyse approximately 20 years of historical market data.

### Portfolio Management and Account System

The application includes an account system that allows users to register, log in, and maintain their own portfolios. Account information and portfolio data are stored persistently using JSON files.

Users can manage their portfolios by buying and selling shares, monitoring their holdings, and tracking their account balances. The application also incorporates an authentication system, including an experimental Vigenère-style encryption approach.

### Financial Analysis and Quantitative Modelling

A major component of the project involves implementing mathematical and statistical techniques used in quantitative finance.

The application calculates several financial metrics, including:

- Historical returns and annualized volatility.
- Beta and expected returns using the Capital Asset Pricing Model (CAPM).
- Sharpe ratio and Jensen's alpha.
- Value at Risk (VaR).
- Price-to-earnings ratios.
- Gordon Growth Model valuations.

It also incorporates technical indicators such as moving averages, Relative Strength Index (RSI), Moving Average Convergence Divergence (MACD), and momentum analysis.

These metrics are used to evaluate stocks and generate experimental BUY, HOLD, and SELL signals based on quantitative scoring and analysis. The project also explores backtesting and next-day price prediction.

### Options Pricing and Derivatives
One of the most technically challenging parts of this project was implementing mathematical models for options pricing.

The application explores the Black-Scholes model for European call and put options, alongside the calculation of option Greeks, including Delta, Gamma, Theta, Vega, and Rho.

I also implemented sensitivity analysis to investigate how changes in underlying stock prices, volatility, interest rates, and time to expiration affect option values.

An additional feature is an implied volatility solver using the bisection method. Rather than simply calculating an option's theoretical price, the algorithm attempts to determine the volatility implied by an observed market price.

The project also explores the Cox-Ross-Rubinstein (CRR) binomial options pricing model and Monte Carlo simulations.

### Options Chain Analysis and Visualization
Using Yahoo Finance options-chain data, the application explores real-world option contracts across different strike prices and expiration dates.

The options analysis includes bid and ask prices, midpoint calculations, contract filtering, and implied volatility calculations.

The project also incorporates implied volatility surfaces to investigate how implied volatility varies across strike prices and expiration dates. These results are presented through visualizations, including two-dimensional heatmaps and three-dimensional plots using Matplotlib.

### Technologies and Libraries
The project was developed primarily in Python and uses several external libraries:

- **Python:** Main programming language.
- **NumPy:** Numerical calculations and mathematical operations.
- **Pandas:** Financial data manipulation and analysis.
- **yfinance:** Retrieval of historical stock prices and options-chain data.
- **Matplotlib:** Financial visualizations, heatmaps, and three-dimensional plots.
- **JSON:** Persistent storage of account and portfolio information.

### Design Decisions and Development
One of the main decisions throughout development was to implement financial concepts mathematically rather than rely entirely on pre-existing financial modelling libraries. This allowed me to explore the underlying mathematics and numerical methods behind quantitative finance.

For example, implementing the implied volatility solver using bisection required understanding numerical root-finding techniques, while implementing Black-Scholes required working with probability distributions, logarithms, exponential functions, and the cumulative normal distribution.

The project evolved considerably throughout its development. It began with basic Python programming, data handling, and financial calculations before progressing into statistical analysis, derivatives pricing, numerical methods, and financial visualization.

Over approximately 146 days, the project became an extensive exploration of how programming and mathematics can be applied to financial markets.

Ultimately, the Waterloo Quantitative Trading Simulator represents my attempt to combine my interests in mathematics, computer science, and quantitative finance into one continuously evolving software project.