import sympy as sp
import matplotlib.pyplot as plt

# Define mathematical symbols
x = sp.symbols('x')

# Create a mathematical expression
equation = (x**2 + 2*x + 1) / (x + 1)

# Convert the expression into LaTeX
latex_equation = sp.latex(equation)

# Create a separate window
fig, ax = plt.subplots(figsize=(9, 3))

# Display the equation
ax.text(
    0.5, 0.5,
    f"${latex_equation}$",
    fontsize=25,
    ha="center",
    va="center"
)

# Remove the axes
ax.axis("off")

plt.title("Mathematical Equation", fontsize=15)

# Open the popup window
plt.show()
