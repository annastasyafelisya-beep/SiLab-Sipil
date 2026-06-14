import os
from bs4 import BeautifulSoup

directory = r"d:/LAB TEKNIK SIPIL/Lab Sipil/Website"
exclude_files = ["login.html"]

auth_script_content = """
// --- AUTHENTICATION GUARD ---
// Redirect to login if not authenticated
if (localStorage.getItem('isLoggedIn') !== 'true') {
    window.location.replace('login.html');
}

// Global Logout Handler
document.addEventListener('DOMContentLoaded', () => {
    const links = document.querySelectorAll('a');
    links.forEach(link => {
        const text = link.innerText.toLowerCase();
        const href = link.getAttribute('href');
        if (text.includes('keluar') || text.includes('logout') || href === 'login.html') {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                localStorage.removeItem('isLoggedIn');
                localStorage.removeItem('userNIM');
                localStorage.removeItem('userName');
                localStorage.removeItem('userRole');
                window.location.replace('login.html');
            });
        }
    });
});
"""

for filename in os.listdir(directory):
    if filename.endswith(".html") and filename not in exclude_files:
        filepath = os.path.join(directory, filename)
        
        with open(filepath, "r", encoding="utf-8") as f:
            html = f.read()
            
        soup = BeautifulSoup(html, "html.parser")
        head = soup.find("head")
        
        if head:
            # Check if already injected
            existing_scripts = head.find_all("script")
            already_injected = any("AUTHENTICATION GUARD" in s.string for s in existing_scripts if s.string)
            
            if not already_injected:
                new_script = soup.new_tag("script")
                new_script.string = auth_script_content
                head.insert(0, new_script)
                
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(str(soup))
                print(f"Injected Auth Guard into {filename}")
            else:
                print(f"Auth Guard already exists in {filename}")

print("Injection process completed.")
