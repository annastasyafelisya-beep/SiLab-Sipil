import os
from bs4 import BeautifulSoup

file_path = r"d:/LAB TEKNIK SIPIL/Lab Sipil/Website/calculator.html"

with open(file_path, "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f, "html.parser")

select = soup.find("select", id="calc-selector")
if select:
    # Update classes on select
    select["class"] = "w-full mt-2 bg-white border border-outline-variant rounded-lg px-4 py-3 font-body-md text-on-surface focus:outline-none focus:ring-2 focus:ring-primary focus:border-primary transition-colors cursor-pointer shadow-sm relative z-50"
    
    # Adding style to ensure native behavior and visibility
    select["style"] = "appearance: auto; -webkit-appearance: auto; -moz-appearance: auto; color: #181d19;"
    
    # Update options to have explicit background and text color
    options = select.find_all("option")
    for opt in options:
        opt["class"] = "text-on-surface bg-white py-2"
        opt["style"] = "color: #181d19; background-color: #ffffff;"
        
        # Add emojis to text for better visual distinction if not already there
        text = opt.text
        if "Jalan & Aspal" in text and "🛣️" not in text:
            opt.string = "🛣️ " + text
        elif "Struktur" in text and "🏗️" not in text:
            opt.string = "🏗️ " + text
        elif "Tanah" in text and "Mekanika" in text and "🌍" not in text:
            opt.string = "🌍 " + text
        elif "Hidrolika" in text and "💧" not in text:
            opt.string = "💧 " + text
        elif "Ukur Tanah" in text and "📐" not in text:
            opt.string = "📐 " + text

with open(file_path, "w", encoding="utf-8") as f:
    f.write(str(soup))

print("Dropdown fixed")
