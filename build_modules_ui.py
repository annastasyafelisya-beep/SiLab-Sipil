import os
from bs4 import BeautifulSoup

file_path = r"d:/LAB TEKNIK SIPIL/Lab Sipil/Website/modules.html"

with open(file_path, "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f, "html.parser")

main = soup.find("main")
if main:
    main.clear()

new_main_content = """
<!-- Main Catalog Container -->
<div class="max-w-7xl mx-auto w-full">
    <!-- Header Section -->
    <div class="flex flex-col md:flex-row justify-between items-start md:items-center gap-4 mb-8">
        <div>
            <h2 class="text-headline-lg font-headline-lg text-primary font-bold">Katalog Modul Praktikum</h2>
            <p class="text-body-md text-on-surface-variant mt-2">Akses seluruh panduan dan modul laboratorium Teknik Sipil secara langsung dari sistem cloud (Google Drive).</p>
        </div>
        <div class="flex items-center gap-2">
            <div class="relative">
                <span class="material-symbols-outlined absolute left-3 top-1/2 -translate-y-1/2 text-secondary">search</span>
                <input type="text" id="search-module" placeholder="Cari modul..." class="pl-10 pr-4 py-2 rounded-full border border-outline-variant bg-surface-container-lowest focus:ring-2 focus:ring-primary focus:outline-none transition-shadow text-body-sm w-full md:w-64" onkeyup="filterModules()">
            </div>
            <button class="p-2 rounded-full bg-surface-container-low hover:bg-surface-container-high transition-colors text-on-surface border border-outline-variant" onclick="loadModules()">
                <span class="material-symbols-outlined text-[20px]">refresh</span>
            </button>
        </div>
    </div>

    <!-- Status Indicator -->
    <div id="loading-indicator" class="flex flex-col items-center justify-center py-12 hidden">
        <span class="material-symbols-outlined animate-spin text-primary text-4xl mb-4">progress_activity</span>
        <p class="text-label-md text-on-surface-variant">Mengambil data dari Google Drive...</p>
    </div>
    
    <div id="error-indicator" class="bg-error-container text-on-error-container p-4 rounded-xl mb-6 hidden flex items-start gap-3">
        <span class="material-symbols-outlined">error</span>
        <div>
            <h4 class="font-bold">Gagal Memuat Modul</h4>
            <p class="text-sm mt-1" id="error-message">Terjadi kesalahan saat menghubungi backend.</p>
        </div>
    </div>

    <!-- Modules Grid -->
    <div id="modules-grid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
        <!-- Module Cards will be injected here -->
    </div>
</div>

<!-- Add API integration script -->
<script src="js/api.js"></script>
<script>
    let allModules = [];

    async function loadModules() {
        const grid = document.getElementById('modules-grid');
        const loader = document.getElementById('loading-indicator');
        const errorBox = document.getElementById('error-indicator');
        const errorMsg = document.getElementById('error-message');
        
        grid.innerHTML = '';
        errorBox.classList.add('hidden');
        loader.classList.remove('hidden');
        
        try {
            const response = await window.DriveAPI.fetchModules();
            if (response.status === 'error') {
                throw new Error(response.message || "Unknown error");
            }
            
            allModules = response.data || [];
            renderModules(allModules);
            
            // If it's mock data, maybe show a little toast or note
            if (response.status === 'mock') {
                console.warn("Using mock data. Google Drive credentials not found on server.");
            }
            
        } catch (error) {
            console.error(error);
            errorMsg.innerText = error.message + "\\nPastikan server backend uvicorn berjalan.";
            errorBox.classList.remove('hidden');
        } finally {
            loader.classList.add('hidden');
        }
    }

    function renderModules(modules) {
        const grid = document.getElementById('modules-grid');
        grid.innerHTML = '';
        
        if (modules.length === 0) {
            grid.innerHTML = `<div class="col-span-full text-center py-12 text-on-surface-variant italic">Tidak ada modul yang ditemukan.</div>`;
            return;
        }
        
        modules.forEach(mod => {
            const card = document.createElement('div');
            card.className = "bg-surface-container-lowest rounded-xl border border-outline-variant overflow-hidden hover:shadow-md transition-shadow group flex flex-col";
            
            card.innerHTML = `
                <div class="h-32 bg-surface-container-low relative flex items-center justify-center overflow-hidden border-b border-outline-variant/30">
                    <div class="absolute inset-0 opacity-10 bg-[url('data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSI0MCIgaGVpZ2h0PSI0MCI+PHBhdGggZD0iTTAgMGg0MHY0MEgweiIgZmlsbD0ibm9uZSIvPjxwaGF0aCBkPSJNMCAwbDIwIDIwTDAgNDBWMHptNDAgMGwtMjAgMjAgMjAgMjBWMHoiIGZpbGw9IiNmZmZmZmYiIGZpbGwtb3BhY2l0eT0iMC4wNSIvPjwvc3ZnPg==')]"></div>
                    <span class="material-symbols-outlined text-6xl text-secondary group-hover:scale-110 transition-transform duration-500">${mod.icon || 'picture_as_pdf'}</span>
                    <div class="absolute top-2 right-2 bg-white/80 backdrop-blur text-xs font-bold px-2 py-1 rounded shadow-sm text-primary">PDF</div>
                </div>
                <div class="p-4 flex flex-col flex-1">
                    <span class="text-[10px] font-bold text-secondary uppercase tracking-wider mb-1">${mod.category || 'Dokumen'}</span>
                    <h3 class="font-headline-sm text-label-md font-bold text-on-surface line-clamp-2 mb-2 group-hover:text-primary transition-colors">${mod.name}</h3>
                    <div class="mt-auto flex items-center justify-between text-xs text-on-surface-variant">
                        <span class="flex items-center gap-1"><span class="material-symbols-outlined text-[14px]">sd_card</span> ${mod.size || 'Unknown'}</span>
                    </div>
                </div>
                <div class="bg-surface-container-lowest border-t border-outline-variant/30 p-3 grid grid-cols-2 gap-2">
                    <a href="${mod.url}" target="_blank" class="text-center py-2 bg-surface-container-low hover:bg-surface-container text-on-surface rounded font-label-sm font-bold transition-colors">Pratinjau</a>
                    <a href="${mod.url}" target="_blank" class="text-center py-2 bg-primary-container hover:bg-primary/20 text-on-primary-container rounded font-label-sm font-bold transition-colors">Unduh</a>
                </div>
            `;
            grid.appendChild(card);
        });
    }

    function filterModules() {
        const query = document.getElementById('search-module').value.toLowerCase();
        const filtered = allModules.filter(mod => 
            mod.name.toLowerCase().includes(query) || 
            (mod.category && mod.category.toLowerCase().includes(query))
        );
        renderModules(filtered);
    }

    // Load modules when DOM is ready
    document.addEventListener('DOMContentLoaded', () => {
        // A little timeout to ensure api.js is loaded
        setTimeout(loadModules, 100);
    });
</script>
"""

if main:
    main.append(BeautifulSoup(new_main_content, "html.parser"))

with open(file_path, "w", encoding="utf-8") as f:
    f.write(str(soup))
print("Rewrite modules.html complete")
