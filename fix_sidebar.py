import os
import glob
from bs4 import BeautifulSoup

DIR = r"d:/LAB TEKNIK SIPIL/Lab Sipil/Website"
MASTER_FILE = os.path.join(DIR, "modules.html")

with open(MASTER_FILE, 'r', encoding='utf-8') as f:
    master_soup = BeautifulSoup(f, 'html.parser')

# Get Master Sidebar
master_sidebar = master_soup.find("aside", id="sidebar")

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

    # 1. Sync Sidebar - find by id="sidebar" regardless of tag name
    sidebar = soup.find(id="sidebar")
    if sidebar and sidebar.name in ['nav', 'aside', 'div']:
        # Create a fresh copy of master sidebar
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

    if changed:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(str(soup))
        print(f"Updated sidebar in {filename}")

print("Done")
