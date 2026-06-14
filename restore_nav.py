import os
import glob
from bs4 import BeautifulSoup

DIR = r"d:/LAB TEKNIK SIPIL/Lab Sipil/Website"

NAV_HTML = """
<nav class="flex-1 py-6 px-4 space-y-2 overflow-y-auto">
<a class="flex items-center gap-4 px-4 py-3 rounded-lg text-on-surface-variant hover:bg-surface-container transition-colors duration-200 hover:scale-[1.02] active:scale-95 text-body-md font-body-md" href="index.html">
<span class="material-symbols-outlined text-secondary">dashboard</span>
<span class="">Dashboard</span>
</a>
<a class="flex items-center gap-4 px-4 py-3 rounded-lg text-on-surface-variant hover:bg-surface-container transition-colors duration-200 hover:scale-[1.02] active:scale-95 text-body-md font-body-md" href="modules.html">
<span class="material-symbols-outlined text-secondary">science</span>
<span class="">Lab Modules</span>
</a>
<a class="flex items-center gap-4 px-4 py-3 rounded-lg text-on-surface-variant hover:bg-surface-container transition-colors duration-200 hover:scale-[1.02] active:scale-95 text-body-md font-body-md" href="calculator.html">
<span class="material-symbols-outlined text-secondary">analytics</span>
<span class="">Data Analysis</span>
</a>
<a class="flex items-center gap-4 px-4 py-3 rounded-lg text-on-surface-variant hover:bg-surface-container transition-colors duration-200 hover:scale-[1.02] active:scale-95 text-body-md font-body-md" href="schedule.html">
<span class="material-symbols-outlined text-secondary">calendar_today</span>
<span class="">Schedule</span>
</a>
<a class="flex items-center gap-4 px-4 py-3 rounded-lg text-on-surface-variant hover:bg-surface-container transition-colors duration-200 hover:scale-[1.02] active:scale-95 text-body-md font-body-md" href="reports.html">
<span class="material-symbols-outlined text-secondary">description</span>
<span class="">Reports</span>
</a>
<a class="flex items-center gap-4 px-4 py-3 rounded-lg text-on-surface-variant hover:bg-surface-container transition-colors duration-200 hover:scale-[1.02] active:scale-95 text-body-md font-body-md" href="inventory.html">
<span class="material-symbols-outlined text-secondary">inventory_2</span>
<span class="">Inventory</span>
</a>
</nav>
"""

ACTIVE_A_CLASS = "flex items-center gap-4 px-4 py-3 rounded-lg text-primary font-bold border-r-4 border-primary bg-surface-container-high hover:scale-[1.02] transition-all duration-200 active:scale-95 text-body-md"
INACTIVE_A_CLASS = "flex items-center gap-4 px-4 py-3 rounded-lg text-on-surface-variant hover:bg-surface-container transition-colors duration-200 hover:scale-[1.02] active:scale-95 text-body-md font-body-md"
ACTIVE_SPAN_CLASS = "material-symbols-outlined icon-fill text-primary"
INACTIVE_SPAN_CLASS = "material-symbols-outlined text-secondary"

for file_path in glob.glob(os.path.join(DIR, "*.html")):
    filename = os.path.basename(file_path)
    with open(file_path, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f, 'html.parser')
    
    sidebar = soup.find(id="sidebar")
    if sidebar:
        # Check if nav already exists
        nav = sidebar.find("nav")
        if not nav:
            # We need to insert it
            # The structure is:
            # <!-- Navigation Links -->
            # <!-- CTA Bottom -->
            # So let's find the CTA Bottom comment or the div before it
            nav_soup = BeautifulSoup(NAV_HTML, 'html.parser')
            
            # Find the comment "<!-- Navigation Links -->"
            import bs4
            comments = sidebar.find_all(string=lambda text: isinstance(text, bs4.Comment))
            nav_comment = None
            for c in comments:
                if "Navigation Links" in c:
                    nav_comment = c
                    break
            
            if nav_comment:
                nav_comment.insert_after(nav_soup)
            else:
                # Just append before the first border-t div
                cta = sidebar.find("div", class_=lambda x: x and "border-t" in x)
                if cta:
                    cta.insert_before(nav_soup)
                else:
                    sidebar.append(nav_soup)
        
        # Now apply active states
        nav = sidebar.find("nav")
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
                        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(str(soup))
        print(f"Restored nav in {filename}")
