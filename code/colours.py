import colorama
from colorama import Style

colorama.init(autoreset=True)

def rgb(r, g, b):
    return f"\033[38;2;{r};{g};{b}m"

def bg_rgb(r, g, b):
    return f"\033[48;2;{r};{g};{b}m"

# --- Original Colors ---
NAVY = rgb(0, 0, 128)
LIME = rgb(50, 205, 50)
CRIMSON = rgb(220, 20, 60)
ORANGE = rgb(255, 165, 0)
PURPLE = rgb(148, 0, 211)

# --- Metallic & Fancy Colors ---
GOLD = rgb(255, 215, 0)
CHAMPAGNE_GOLD = rgb(247, 231, 206)
SILVER = rgb(192, 192, 192)
PLATINUM = rgb(229, 228, 226)
ROSE_GOLD = rgb(230, 180, 184)
BRONZE = rgb(205, 127, 50)

# --- Aesthetic & Pastel Colors ---
LAVENDER = rgb(200, 162, 255)
MINT = rgb(152, 255, 152)
PEACH = rgb(255, 203, 164)
BABY_BLUE = rgb(137, 207, 240)
SAKURA_PINK = rgb(255, 183, 197)

# --- Glowy Neon Colors ---
NEON_CYAN = rgb(0, 255, 255)
NEON_PINK = rgb(255, 20, 147)
ELECTRIC_PURPLE = rgb(191, 0, 255)
LASER_GREEN = rgb(57, 255, 20)

# --- Glow Effect Helper ---
def glow(text, fg_tuple, bg_tuple):
    fg = rgb(*fg_tuple)
    bg = bg_rgb(*bg_tuple)
    return f"{Style.BRIGHT}{fg}{bg} {text} "

# Test out your fancy & metallic colors!
print(Style.BRIGHT + GOLD + "✦ 24K Luxury Gold Text ✦")
print(Style.BRIGHT + SILVER + "✦ Sleek Sterling Silver Text ✦")
print(ROSE_GOLD + "✧ Aesthetic Rose Gold Text ✧")
print(LAVENDER + "✧ Dreamy Pastel Lavender ✧")
print(MINT + "✧ Soft Aesthetic Mint ✧")

# Test out the "Glow" effect (bright neon text over a matching dark aura)
print(glow("NEON CYBER CYAN GLOW", (0, 255, 255), (0, 45, 55)))
print(glow("ELECTRIC PINK GLOW", (255, 105, 180), (55, 0, 30)))
print(glow("ROYAL GOLD GLOW", (255, 223, 0), (50, 40, 0)))



# --- Precious Gemstones & Royal Colors ---
EMERALD = rgb(80, 200, 120)
SAPPHIRE = rgb(15, 82, 186)
RUBY = rgb(224, 17, 95)
AMETHYST = rgb(153, 102, 204)
DIAMOND = rgb(185, 242, 255)
TOPAZ = rgb(255, 200, 124)
OBSIDIAN = rgb(90, 95, 110)

# --- Iridescent & Holographic Vibes ---
HOLO_PINK = rgb(255, 153, 230)
HOLO_BLUE = rgb(140, 220, 255)
HOLO_MINT = rgb(160, 255, 215)
PEARL = rgb(240, 234, 214)
OPAL = rgb(168, 195, 188)

# --- Cosmic & Vaporwave ---
STARLIGHT = rgb(255, 250, 205)
NEBULA_PINK = rgb(255, 85, 163)
GALAXY_INDIGO = rgb(75, 0, 130)
SUPERNOVA = rgb(255, 110, 64)
CYBER_YELLOW = rgb(255, 230, 0)

# --- Tropical & Sunset ---
CORAL = rgb(255, 127, 80)
TURQUOISE = rgb(64, 224, 208)
HIBISCUS = rgb(235, 52, 110)
MANGO = rgb(255, 195, 36)
OCEAN_TEAL = rgb(0, 150, 152)

# --- Shimmer / Metallic Shine Effect ---
def shimmer(text, color1, color2):
    """Creates a glossy light-reflection sweep across text"""
    result = ""
    length = len(text)
    for i, char in enumerate(text):
        # Makes the center of the text shine brighter like polished metal/gem
        wave = 1.0 - abs((i / max(length - 1, 1)) * 2 - 1)
        r = int(color1[0] + (color2[0] - color1[0]) * wave)
        g = int(color1[1] + (color2[1] - color1[1]) * wave)
        b = int(color1[2] + (color2[2] - color1[2]) * wave)
        result += f"{Style.BRIGHT}{rgb(r, g, b)}{char}"
    return result

# Test the new colors!
print(Style.BRIGHT + EMERALD + "◆ Radiant Emerald Green ◆")
print(Style.BRIGHT + DIAMOND + "◆ Ice Cold Diamond Blue ◆")
print(Style.BRIGHT + RUBY + "◆ Deep Royal Ruby Red ◆")
print(NEBULA_PINK + "★ Cosmic Nebula Pink ★")
print(TURQUOISE + "☀ Caribbean Turquoise Water ☀")

# Test the glossy "Shimmer" reflection effect!
print(shimmer("✦ POLISHED 24K GOLD SHIMMER ✦", (184, 134, 11), (255, 250, 205)))
print(shimmer("✦ HOLOGRAPHIC DIAMOND SHINE ✦", (120, 180, 255), (255, 255, 255)))
print(shimmer("✦ ROYAL AMETHYST GLOW ✦", (102, 51, 153), (240, 190, 255)))



# --- Magenta & Crimson Shades ---
CRIMSON = rgb(220, 20, 60)
VELVET_CRIMSON = rgb(175, 18, 55)
ELECTRIC_MAGENTA = rgb(255, 0, 144)
DEEP_MAGENTA = rgb(199, 21, 133)
NEON_BERRY = rgb(255, 45, 115)

# --- Aesthetic Lilac & Violet Shades ---
SOFT_LILAC = rgb(200, 162, 200)
GLOW_LILAC = rgb(221, 160, 255)
DUSTY_LILAC = rgb(175, 145, 205)
CYBER_VIOLET = rgb(155, 48, 255)
ORCHID = rgb(218, 112, 214)

# --- Black-Scholes Dark & Quant Accents ---
VOID_BLACK_BG = bg_rgb(15, 15, 22)       # Sleek dark terminal card background
SLATE_DARK_BG = bg_rgb(28, 25, 38)       # Subtle purple-tinted dark background
QUANT_SILVER = rgb(210, 215, 230)        # Crisp silver-white for numbers/formulas
ALPHA_MINT = rgb(0, 255, 170)            # High-contrast teal/mint for positive Delta/P&L
GAMMA_GOLD = rgb(255, 205, 75)           # Warm gold for volatility/Greek highlights

# --- Gradient Helper ---
def flow(text, start_rgb, end_rgb):
    result = ""
    length = len(text)
    for i, char in enumerate(text):
        ratio = i / max(length - 1, 1)
        r = int(start_rgb[0] + (end_rgb[0] - start_rgb[0]) * ratio)
        g = int(start_rgb[1] + (end_rgb[1] - start_rgb[1]) * ratio)
        b = int(start_rgb[2] + (end_rgb[2] - start_rgb[2]) * ratio)
        result += f"{Style.BRIGHT}{rgb(r, g, b)}{char}"
    return result

# --- Test the Aesthetic Shades ---
print(Style.BRIGHT + CRIMSON + "◆ CRIMSON: Deep & Dramatic ◆")
print(Style.BRIGHT + ELECTRIC_MAGENTA + "◆ ELECTRIC MAGENTA: Vibrant Neon ◆")
print(Style.BRIGHT + GLOW_LILAC + "✧ GLOW LILAC: Dreamy Aesthetic ✧")
print(SOFT_LILAC + "✧ SOFT LILAC: Pastel & Smooth ✧")

# --- Black-Scholes Quant Terminal Vibe ---
print("\n" + VOID_BLACK_BG + Style.BRIGHT + GLOW_LILAC + "  ∑ BLACK-SCHOLES PRICING ENGINE  ")
print(SLATE_DARK_BG + QUANT_SILVER + "  Δ (Delta): " + ALPHA_MINT + "+0.6420  " + QUANT_SILVER + "|  Γ (Gamma): " + GAMMA_GOLD + "0.0315  ")
print(SLATE_DARK_BG + QUANT_SILVER + "  Θ (Theta): " + CRIMSON + "-0.0480  " + QUANT_SILVER + "|  ν (Vega):  " + ELECTRIC_MAGENTA + "0.1890  \n")

# --- Smooth Aesthetic Flows ---
print(flow("✦ CRIMSON TO ELECTRIC MAGENTA FLOW ✦", (220, 20, 60), (255, 0, 144)))
print(flow("✦ ELECTRIC MAGENTA TO GLOW LILAC ✦", (255, 0, 144), (221, 160, 255)))
print(flow("✦ BLACK-SCHOLES: LILAC TO CYBER VIOLET ✦", (221, 160, 255), (138, 43, 226)))


print("TESTING")
print(shimmer("✦ 67 on the black scholes model ✦", (184, 134, 11), (255, 250, 205)))