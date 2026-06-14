import os
import glob
from bs4 import BeautifulSoup
import re

DIR = r"d:/LAB TEKNIK SIPIL/Lab Sipil/Website"
MASTER_FILE = os.path.join(DIR, "modules.html")

LOGO_NEW = "https://assets.nsd.co.id/images/kampus/logo/Universitas-Muhammadiyah-Pare-Pare.png"

with open(MASTER_FILE, 'r', encoding='utf-8') as f:
    master_soup = BeautifulSoup(f, 'html.parser')

# Get Master Tailwind Config
master_tailwind = master_soup.find("script", id="tailwind-config")

# Get Master Sidebar
master_sidebar = master_soup.find("aside", id="sidebar")

# Get Master Header
master_header = master_soup.find("header")

# Update logo in Master Sidebar
for img in master_sidebar.find_all("img"):
    if "umpar.ac.id" in img.get("src", "") or "nsd.co.id" in img.get("src", ""):
        img["src"] = LOGO_NEW

ACTIVE_A_CLASS = "flex items-center gap-4 px-4 py-3 rounded-lg text-primary font-bold border-r-4 border-primary bg-surface-container-high hover:scale-[1.02] transition-all duration-200 active:scale-95 text-body-md"
INACTIVE_A_CLASS = "flex items-center gap-4 px-4 py-3 rounded-lg text-on-surface-variant hover:bg-surface-container transition-colors duration-200 hover:scale-[1.02] active:scale-95 text-body-md font-body-md"
ACTIVE_SPAN_CLASS = "material-symbols-outlined icon-fill text-primary"
INACTIVE_SPAN_CLASS = "material-symbols-outlined text-secondary"

files = glob.glob(os.path.join(DIR, "*.html"))

for file_path in files:
    filename = os.path.basename(file_path)
    with open(file_path, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f, 'html.parser')
    
    changed = False

    # 1. Sync Tailwind config
    tailwind = soup.find("script", id="tailwind-config")
    if tailwind and master_tailwind:
        tailwind.replace_with(BeautifulSoup(str(master_tailwind), 'html.parser'))
        changed = True

    # 2. Sync Sidebar
    sidebar = soup.find("aside", id="sidebar")
    if sidebar and master_sidebar:
        new_sidebar_soup = BeautifulSoup(str(master_sidebar), 'html.parser')
        new_sidebar = new_sidebar_soup.find("aside", id="sidebar")
        
        # Adjust active states
        nav = new_sidebar.find("nav")
        if nav:
            for a in nav.find_all("a"):
                href = a.get("href", "")
                icon_span = a.find("span", class_="material-symbols-outlined")
                
                if href == filename:
                    a["class"] = ACTIVE_A_CLASS
                    if icon_span:
                        icon_span["class"] = ACTIVE_SPAN_CLASS
                else:
                    a["class"] = INACTIVE_A_CLASS
                    if icon_span:
                        icon_span["class"] = INACTIVE_SPAN_CLASS
        
        sidebar.replace_with(new_sidebar)
        changed = True

    # 3. Sync Header
    # The header might just be the first <header> tag
    header = soup.find("header")
    if header and master_header:
        header.replace_with(BeautifulSoup(str(master_header), 'html.parser'))
        changed = True

    # 4. Remove redundant mobile footer nav
    navs = soup.find_all("nav")
    for n in navs:
        # heuristic for mobile footer nav
        classes = n.get("class", [])
        classes_str = " ".join(classes).lower()
        if "fixed" in classes_str and "bottom-0" in classes_str and ("md:hidden" in classes_str or "sm:hidden" in classes_str):
            n.decompose()
            changed = True

    # 5. Global Logo Update (just in case there are other logos)
    for img in soup.find_all("img"):
        src = img.get("src", "")
        if "umpar.ac.id" in src or "Universitas-Muhammadiyah-Pare-Pare.png" in src:
            if src != LOGO_NEW:
                img["src"] = LOGO_NEW
                changed = True

    if changed:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(str(soup))
        print(f"Updated {filename}")

print("Done")
