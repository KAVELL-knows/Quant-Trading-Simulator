#This is my very own pricing model that I created
import math
import matplotlib.pyplot as plt
from os import name
import sympy as sp
import colorama
from colorama import Fore, Back, Style
from colours import *
name = "Kavel"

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
    