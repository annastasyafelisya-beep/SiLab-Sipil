import os
from bs4 import BeautifulSoup

directory = r"d:/LAB TEKNIK SIPIL/Lab Sipil/Website"
exclude_files = ["login.html"]

global_search_script = """
// --- GLOBAL SEARCH ---
function handleGlobalSearch(event) {
    if (event.key === 'Enter') {
        const query = event.target.value;
        if (query.trim() !== '') {
            window.location.href = 'modules.html?q=' + encodeURIComponent(query);
        }
    }
}
"""

for filename in os.listdir(directory):
    if filename.endswith(".html") and filename not in exclude_files:
        filepath = os.path.join(directory, filename)
        
        with open(filepath, "r", encoding="utf-8") as f:
            html = f.read()
            
        soup = BeautifulSoup(html, "html.parser")
        
        # Inject script if not present
        head = soup.find("head")
        if head:
            existing_scripts = head.find_all("script")
            already_injected = any("GLOBAL SEARCH" in s.string for s in existing_scripts if s.string)
            if not already_injected:
                new_script = soup.new_tag("script")
                new_script.string = global_search_script
                head.append(new_script)
                
        # Find global search input and add ID and Event
        # The placeholder was "Cari modul..."
        inputs = soup.find_all("input", {"placeholder": "Cari modul..."})
        for inp in inputs:
            inp['id'] = "global-search-input"
            inp['onkeypress'] = "handleGlobalSearch(event)"
            inp['placeholder'] = "Cari modul / standar..."
            
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(str(soup))
        print(f"Updated search on {filename}")

print("Search update completed.")
