import os
import glob
from bs4 import BeautifulSoup
import re

DIR = r"d:/LAB TEKNIK SIPIL/Lab Sipil/Website"
MASTER_FILE = os.path.join(DIR, "modules.html")

with open(MASTER_FILE, 'r', encoding='utf-8') as f:
    master_soup = BeautifulSoup(f, 'html.parser')

master_header = master_soup.find("header")

# Enriched Tailwind Config
tailwind_script = """<script id="tailwind-config">
        tailwind.config = {
            darkMode: "class",
            theme: {
                extend: {
                    "colors": {
                        "background-off-white": "#F8F9FA",
                        "tertiary-container": "#943e46",
                        "outline-variant": "#708090",
                        "secondary-container": "#cbe7f5",
                        "safety-orange": "#000080",
                        "on-primary-container": "#8ee4a6",
                        "inverse-primary": "#83d99c",
                        "secondary-fixed": "#cbe7f5",
                        "background": "#f6fbf3",
                        "surface-container": "#ebefe8",
                        "on-secondary-fixed": "#021f29",
                        "on-surface": "#181d19",
                        "inverse-on-surface": "#eef2eb",
                        "surface": "#f6fbf3",
                        "on-primary-fixed-variant": "#00522a",
                        "tertiary": "#762730",
                        "on-surface-variant": "#3f4940",
                        "on-secondary-fixed-variant": "#304a55",
                        "on-tertiary-fixed": "#40000c",
                        "surface-tint": "#0b6d3b",
                        "surface-container-high": "#e5e9e2",
                        "secondary": "#708090",
                        "inverse-surface": "#2d322d",
                        "tertiary-fixed": "#ffdada",
                        "primary": "#800000",
                        "surface-bright": "#f6fbf3",
                        "on-primary-fixed": "#00210e",
                        "on-error": "#ffffff",
                        "secondary-fixed-dim": "#afcbd8",
                        "outline": "#708090",
                        "on-background": "#181d19",
                        "error-container": "#ffdad6",
                        "surface-container-lowest": "#ffffff",
                        "primary-container": "#800000",
                        "on-secondary": "#ffffff",
                        "primary-fixed": "#9ef6b6",
                        "surface-variant": "#dfe4dd",
                        "tertiary-fixed-dim": "#ffb3b6",
                        "text-muted": "#6C757D",
                        "on-tertiary-container": "#ffc3c5",
                        "surface-container-low": "#f1f5ee",
                        "on-tertiary-fixed-variant": "#7b2b34",
                        "error": "#ba1a1a",
                        "danger-red": "#DC3545",
                        "surface-dim": "#d7dbd4",
                        "on-secondary-container": "#4e6874",
                        "on-primary": "#ffffff",
                        "on-tertiary": "#ffffff",
                        "surface-container-highest": "#dfe4dd",
                        "primary-fixed-dim": "#83d99c",
                        "on-error-container": "#93000a",
                        "text-charcoal": "#212529",
                        "concrete-grey": "#546E7A",
                        "navy-blue": "#000080",
                        "structural-slate": "#708090"
                    },
                    "borderRadius": {
                        "DEFAULT": "0.125rem",
                        "lg": "0.25rem",
                        "xl": "0.5rem",
                        "full": "0.75rem"
                    },
                    "spacing": {
                        "xs": "4px",
                        "sm": "8px",
                        "md": "16px",
                        "lg": "24px",
                        "xl": "32px",
                        "sidebar-width": "280px",
                        "margin-mobile": "16px",
                        "margin-desktop": "32px",
                        "gutter": "24px",
                        "sidebar-collapsed": "80px",
                        "unit": "8px",
                        "container-max": "1280px"
                    },
                    "fontFamily": {
                        "headline-md": ["Montserrat"],
                        "body-lg": ["Open Sans"],
                        "headline-sm": ["Montserrat"],
                        "label-md": ["JetBrains Mono"],
                        "headline-lg-mobile": ["Montserrat"],
                        "headline-lg": ["Montserrat"],
                        "body-md": ["Open Sans"],
                        "label-sm": ["JetBrains Mono"],
                        "body-sm": ["Open Sans"]
                    },
                    "fontSize": {
                        "headline-md": ["24px", { "lineHeight": "1.3", "fontWeight": "600" }],
                        "body-lg": ["18px", { "lineHeight": "1.6", "fontWeight": "400" }],
                        "headline-sm": ["20px", { "lineHeight": "1.4", "fontWeight": "600" }],
                        "label-md": ["14px", { "lineHeight": "1.4", "fontWeight": "500" }],
                        "headline-lg-mobile": ["24px", { "lineHeight": "1.2", "fontWeight": "700" }],
                        "headline-lg": ["32px", { "lineHeight": "1.2", "fontWeight": "700" }],
                        "body-md": ["16px", { "lineHeight": "1.5", "fontWeight": "400" }],
                        "label-sm": ["12px", { "lineHeight": "1.4", "fontWeight": "500" }],
                        "body-sm": ["14px", { "lineHeight": "1.5", "fontWeight": "400" }]
                    }
                }
            }
        }
    </script>"""

files = glob.glob(os.path.join(DIR, "*.html"))

for file_path in files:
    filename = os.path.basename(file_path)
    with open(file_path, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f, 'html.parser')
    
    changed = False

    # 1. Update Tailwind config
    tailwind = soup.find("script", id="tailwind-config")
    if tailwind:
        tailwind.replace_with(BeautifulSoup(tailwind_script, 'html.parser'))
        changed = True

    # 2. Check if missing <header> and inject it before <main>
    header = soup.find("header")
    main = soup.find("main")
    if not header and main and master_header:
        main.insert_before(BeautifulSoup(str(master_header), 'html.parser'))
        changed = True
        
    # 3. Clean up any remaining mobile navs that look like top bars but shouldn't be there 
    # Since we use Master Header, we don't need other top-level <nav> except sidebar.
    for n in soup.find_all("nav"):
        if n.get("id") != "sidebar":
            n.decompose()
            changed = True

    # Ensure <main> has correct layout margin for desktop sidebar
    # If a main has 'md:ml-64' or similar, we might want to replace it with 'md:ml-sidebar-width'
    if main:
        classes = main.get("class", [])
        new_classes = []
        for c in classes:
            if c.startswith('md:ml-'):
                new_classes.append('md:ml-sidebar-width')
            else:
                new_classes.append(c)
        if 'md:ml-sidebar-width' not in new_classes and 'md:ml-64' not in new_classes:
            new_classes.append('md:ml-sidebar-width')
        if 'pt-24' not in new_classes and 'mt-16' not in new_classes:
            new_classes.append('pt-24') # push down below header
        
        if classes != new_classes:
            main['class'] = new_classes
            changed = True

    if changed:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(str(soup))
        print(f"Updated {filename}")

print("Done")
