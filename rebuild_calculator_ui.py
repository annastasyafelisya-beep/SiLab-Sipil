import os
from bs4 import BeautifulSoup

file_path = r"d:/LAB TEKNIK SIPIL/Lab Sipil/Website/calculator.html"

# We will read the whole file, but we will overwrite the <main> block and the inline scripts.
with open(file_path, "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f, "html.parser")

main = soup.find("main")
if main:
    main.clear()

new_main_content = """
<!-- Left Side: Input Form -->
<section class="w-full lg:w-1/3 flex flex-col gap-md h-full overflow-y-auto pr-sm custom-scrollbar mb-4 lg:mb-0">
    <div class="bg-surface-container-lowest custom-border rounded-xl p-md flex flex-col gap-md">
        <div class="border-b border-outline-variant pb-sm">
            <h3 class="font-headline-md text-headline-md text-on-surface">Parameter Input</h3>
            <p class="font-body-sm text-body-sm text-on-surface-variant mt-1 mb-3">Pilih laboratorium pengujian:</p>
            
            <!-- TABS instead of Dropdown -->
            <div class="flex flex-col gap-2">
                <button onclick="changeCalculator('asphalt', this)" class="calc-tab w-full text-left px-4 py-2 rounded-lg font-label-md transition-colors bg-primary-container text-on-primary">🛣️ Jalan & Aspal (Marshall)</button>
                <button onclick="changeCalculator('structures', this)" class="calc-tab w-full text-left px-4 py-2 rounded-lg font-label-md transition-colors bg-surface-container-low text-on-surface hover:bg-surface-container-high border border-outline-variant">🏗️ Struktur & Bahan (Kuat Tekan)</button>
                <button onclick="changeCalculator('soil', this)" class="calc-tab w-full text-left px-4 py-2 rounded-lg font-label-md transition-colors bg-surface-container-low text-on-surface hover:bg-surface-container-high border border-outline-variant">🌍 Mekanika Tanah (DCP)</button>
                <button onclick="changeCalculator('hydraulics', this)" class="calc-tab w-full text-left px-4 py-2 rounded-lg font-label-md transition-colors bg-surface-container-low text-on-surface hover:bg-surface-container-high border border-outline-variant">💧 Hidrolika (Flume Test)</button>
                <button onclick="changeCalculator('surveying', this)" class="calc-tab w-full text-left px-4 py-2 rounded-lg font-label-md transition-colors bg-surface-container-low text-on-surface hover:bg-surface-container-high border border-outline-variant">📐 Ilmu Ukur Tanah (Polygon)</button>
            </div>
        </div>

        <!-- FORM: ASPHALT -->
        <form id="form-asphalt" class="flex flex-col gap-md calc-form" onsubmit="event.preventDefault(); runAnalysis('asphalt');">
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-on-surface">Berat Agregat (g)</label>
                <input id="asphalt-berat" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2 focus:ring-2 focus:ring-primary focus:outline-none" type="number" value="1200" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-on-surface">Volume (cm³)</label>
                <input id="asphalt-volume" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2 focus:ring-2 focus:ring-primary focus:outline-none" type="number" value="550" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-on-surface">Slump (mm)</label>
                <input id="asphalt-slump" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2 focus:ring-2 focus:ring-primary focus:outline-none" type="number" value="12" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-on-surface">Beban Maksimum (kN)</label>
                <input id="asphalt-beban" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2 focus:ring-2 focus:ring-primary focus:outline-none" step="0.1" type="number" value="45.5" required/>
            </div>
            <button class="bg-[#000080] text-white font-label-md py-sm px-md rounded mt-sm hover:opacity-90 transition-colors submit-btn flex items-center justify-center gap-2" type="submit">
                <span class="material-symbols-outlined">calculate</span> Jalankan Analisis
            </button>
        </form>

        <!-- FORM: STRUCTURES -->
        <form id="form-structures" class="flex flex-col gap-md calc-form hidden" onsubmit="event.preventDefault(); runAnalysis('structures');">
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-on-surface">Diameter Silinder (mm)</label>
                <input id="struct-diameter" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2 focus:ring-2 focus:ring-primary focus:outline-none" type="number" value="150" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-on-surface">Tinggi Silinder (mm)</label>
                <input id="struct-tinggi" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2 focus:ring-2 focus:ring-primary focus:outline-none" type="number" value="300" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-on-surface">Beban Hancur (kN)</label>
                <input id="struct-beban" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2 focus:ring-2 focus:ring-primary focus:outline-none" step="0.1" type="number" value="350" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-on-surface">Umur Beton (Hari)</label>
                <input id="struct-umur" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2 focus:ring-2 focus:ring-primary focus:outline-none" type="number" value="14" required/>
            </div>
            <button class="bg-[#000080] text-white font-label-md py-sm px-md rounded mt-sm hover:opacity-90 transition-colors submit-btn flex items-center justify-center gap-2" type="submit">
                <span class="material-symbols-outlined">calculate</span> Jalankan Analisis
            </button>
        </form>

        <!-- FORM: SOIL -->
        <form id="form-soil" class="flex flex-col gap-md calc-form hidden" onsubmit="event.preventDefault(); runAnalysis('soil');">
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-on-surface">Penetrasi DCP (mm/blow)</label>
                <input id="soil-penetrasi" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2 focus:ring-2 focus:ring-primary focus:outline-none" step="0.1" type="number" value="15" required/>
            </div>
            <button class="bg-[#000080] text-white font-label-md py-sm px-md rounded mt-sm hover:opacity-90 transition-colors submit-btn flex items-center justify-center gap-2" type="submit">
                <span class="material-symbols-outlined">calculate</span> Jalankan Analisis
            </button>
        </form>

        <!-- FORM: HYDRAULICS -->
        <form id="form-hydraulics" class="flex flex-col gap-md calc-form hidden" onsubmit="event.preventDefault(); runAnalysis('hydraulics');">
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-on-surface">Lebar Saluran (m)</label>
                <input id="hydro-lebar" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2 focus:ring-2 focus:ring-primary focus:outline-none" step="0.01" type="number" value="0.4" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-on-surface">Kedalaman Air (m)</label>
                <input id="hydro-kedalaman" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2 focus:ring-2 focus:ring-primary focus:outline-none" step="0.01" type="number" value="0.3" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-on-surface">Tinggi Pelimpah (m)</label>
                <input id="hydro-pelimpah" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2 focus:ring-2 focus:ring-primary focus:outline-none" step="0.01" type="number" value="0.15" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-on-surface">Waktu Aliran (detik)</label>
                <input id="hydro-waktu" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2 focus:ring-2 focus:ring-primary focus:outline-none" step="0.1" type="number" value="10" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-on-surface">Volume Tampungan (m³)</label>
                <input id="hydro-volume" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2 focus:ring-2 focus:ring-primary focus:outline-none" step="0.01" type="number" value="0.5" required/>
            </div>
            <button class="bg-[#000080] text-white font-label-md py-sm px-md rounded mt-sm hover:opacity-90 transition-colors submit-btn flex items-center justify-center gap-2" type="submit">
                <span class="material-symbols-outlined">calculate</span> Jalankan Analisis
            </button>
        </form>
        
        <!-- FORM: SURVEYING -->
        <form id="form-surveying" class="flex flex-col gap-md calc-form hidden" onsubmit="event.preventDefault(); runAnalysis('surveying');">
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-on-surface">Titik Awal X</label>
                <input id="surv-x" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2 focus:ring-2 focus:ring-primary focus:outline-none" type="number" value="1000" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-on-surface">Titik Awal Y</label>
                <input id="surv-y" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2 focus:ring-2 focus:ring-primary focus:outline-none" type="number" value="1000" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-on-surface">Azimuth Awal (°)</label>
                <input id="surv-azimuth" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2 focus:ring-2 focus:ring-primary focus:outline-none" type="number" value="90" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-on-surface">Jarak P1 (m)</label>
                <input id="surv-jarak" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2 focus:ring-2 focus:ring-primary focus:outline-none" type="number" value="50" required/>
            </div>
            <button class="bg-[#000080] text-white font-label-md py-sm px-md rounded mt-sm hover:opacity-90 transition-colors submit-btn flex items-center justify-center gap-2" type="submit">
                <span class="material-symbols-outlined">calculate</span> Jalankan Analisis
            </button>
        </form>
    </div>
    
    <div class="bg-surface-container-low rounded-lg p-sm border border-outline-variant flex items-center justify-between mt-auto">
        <div class="flex items-center gap-xs">
            <span class="material-symbols-outlined text-[#000080]">terminal</span>
            <span class="font-label-md text-label-md text-on-surface-variant">Powered by Python API</span>
        </div>
        <span class="flex h-2 w-2 relative">
            <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-[#000080] opacity-75"></span>
            <span class="relative inline-flex rounded-full h-2 w-2 bg-[#000080]"></span>
        </span>
    </div>
</section>

<!-- Right Side: Visualization & Results -->
<section class="w-full lg:w-2/3 flex flex-col gap-md h-full overflow-hidden">
    <!-- Chart Area (Restored for aesthetics) -->
    <div class="bg-surface-container-lowest custom-border rounded-xl p-md flex-1 flex flex-col min-h-[250px] lg:min-h-[300px]">
        <div class="flex justify-between items-center border-b border-outline-variant pb-sm mb-sm">
            <h3 class="font-headline-md text-headline-md text-on-surface" id="chart-title">Visualisasi Analisis</h3>
            <div class="flex gap-xs">
                <button class="p-1 rounded hover:bg-surface-container text-on-surface-variant"><span class="material-symbols-outlined text-sm">zoom_in</span></button>
                <button class="p-1 rounded hover:bg-surface-container text-on-surface-variant"><span class="material-symbols-outlined text-sm">download</span></button>
            </div>
        </div>
        <div class="flex-1 relative w-full h-full bg-surface-container-low rounded custom-border overflow-hidden flex items-center justify-center">
            <!-- Decorative graph placeholder -->
            <div class="absolute inset-0 opacity-20" style="background-image: radial-gradient(#708090 1px, transparent 1px); background-size: 20px 20px;"></div>
            <svg class="absolute inset-0 w-full h-full p-md" preserveaspectratio="none" viewbox="0 0 100 100">
                <polyline fill="none" points="0,90 20,70 40,30 60,10 80,40 100,80" stroke="#800000" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"></polyline>
                <circle cx="20" cy="70" fill="#000080" r="1.5"></circle>
                <circle cx="40" cy="30" fill="#000080" r="1.5"></circle>
                <circle cx="60" cy="10" fill="#000080" r="1.5"></circle>
                <circle cx="80" cy="40" fill="#000080" r="1.5"></circle>
                <!-- axes -->
                <line stroke="#708090" stroke-width="0.5" x1="0" x2="100" y1="100" y2="100"></line>
                <line stroke="#708090" stroke-width="0.5" x1="0" x2="0" y1="0" y2="100"></line>
            </svg>
            <div class="absolute bottom-2 right-2 bg-surface-container-lowest p-xs rounded border border-outline-variant text-[10px] text-on-surface-variant opacity-80">Data Grafik Tersimulasi</div>
        </div>
    </div>

    <!-- Table Area -->
    <div class="bg-surface-container-lowest custom-border rounded-xl flex flex-col h-64 shrink-0">
        <div class="p-sm bg-surface-container-low border-b border-outline-variant rounded-t-xl flex justify-between items-center">
            <h4 class="font-headline-sm text-headline-sm text-on-surface" id="table-title">Riwayat Hasil Kalkulasi</h4>
            <button onclick="document.getElementById('results-tbody').innerHTML='';" class="text-xs text-danger-red font-bold hover:underline flex items-center"><span class="material-symbols-outlined text-[14px]">delete</span> Bersihkan</button>
        </div>
        <div class="flex-1 overflow-auto">
            <table class="w-full text-left border-collapse min-w-[600px]">
                <thead class="sticky top-0 bg-surface-container-lowest shadow-sm z-10" id="results-thead">
                    <tr>
                        <th class="p-xs pl-md font-headline-sm text-label-md text-maroon border-b custom-border">Waktu</th>
                        <th class="p-xs font-headline-sm text-label-md text-maroon border-b custom-border">Laboratorium</th>
                        <th class="p-xs font-headline-sm text-label-md text-maroon border-b custom-border w-1/2">Detail Hasil (Mudah Dibaca)</th>
                        <th class="p-xs pr-md font-headline-sm text-label-md text-maroon border-b custom-border">Status</th>
                    </tr>
                </thead>
                <tbody class="font-body-sm text-body-sm text-on-surface" id="results-tbody">
                    <tr>
                        <td colspan="4" class="text-center p-4 text-on-surface-variant italic">Belum ada analisis yang dijalankan.</td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
</section>
"""

if main:
    main.append(BeautifulSoup(new_main_content, "html.parser"))

# Now let's remove OLD script that might interfere
scripts = soup.find_all("script")
for s in scripts:
    if s.string and "changeCalculator" in s.string:
        s.decompose()

body = soup.find("body")
inline_js = """
function changeCalculator(type, btnElement) {
    // Reset all tabs styles
    const tabs = document.querySelectorAll('.calc-tab');
    tabs.forEach(t => {
        t.classList.remove('bg-primary-container', 'text-on-primary', 'border-transparent');
        t.classList.add('bg-surface-container-low', 'text-on-surface', 'border-outline-variant');
    });
    
    // Set active tab style
    btnElement.classList.remove('bg-surface-container-low', 'text-on-surface', 'border-outline-variant');
    btnElement.classList.add('bg-primary-container', 'text-on-primary', 'border-transparent');
    
    // Hide all forms
    document.querySelectorAll('.calc-form').forEach(form => form.classList.add('hidden'));
    // Show selected form
    document.getElementById('form-' + type).classList.remove('hidden');
    
    // Change Titles
    const labNames = {
        'asphalt': 'Jalan & Aspal (Marshall Test)',
        'structures': 'Struktur & Bahan (Kuat Tekan Beton)',
        'soil': 'Mekanika Tanah (DCP)',
        'hydraulics': 'Hidrolika (Flume Test)',
        'surveying': 'Ilmu Ukur Tanah (Polygon)'
    };
    document.getElementById('chart-title').innerText = "Visualisasi Analisis: " + labNames[type];
}

async function runAnalysis(type) {
    const form = document.getElementById('form-' + type);
    const btn = form.querySelector('.submit-btn');
    const origText = btn.innerHTML;
    btn.innerHTML = '<span class="material-symbols-outlined align-middle mr-1 text-[18px] animate-spin">refresh</span> Memproses...';
    btn.disabled = true;
    
    let data = {};
    let result = null;
    
    try {
        if (type === 'asphalt') {
            data = {
                berat_agregat: parseFloat(document.getElementById('asphalt-berat').value),
                volume: parseFloat(document.getElementById('asphalt-volume').value),
                slump: parseFloat(document.getElementById('asphalt-slump').value),
                beban_maksimum: parseFloat(document.getElementById('asphalt-beban').value)
            };
            result = await window.CalculatorAPI.calculateMarshall(data);
        } else if (type === 'structures') {
            data = {
                diameter: parseFloat(document.getElementById('struct-diameter').value),
                tinggi: parseFloat(document.getElementById('struct-tinggi').value),
                beban_hancur: parseFloat(document.getElementById('struct-beban').value),
                umur_hari: parseInt(document.getElementById('struct-umur').value)
            };
            result = await window.CalculatorAPI.calculateKuatTekan(data);
        } else if (type === 'soil') {
            data = { penetrasi_per_tumbukan: parseFloat(document.getElementById('soil-penetrasi').value) };
            result = await window.CalculatorAPI.calculateDCP(data);
        } else if (type === 'hydraulics') {
            data = {
                lebar_saluran: parseFloat(document.getElementById('hydro-lebar').value),
                kedalaman_air: parseFloat(document.getElementById('hydro-kedalaman').value),
                tinggi_pelimpah: parseFloat(document.getElementById('hydro-pelimpah').value),
                waktu_aliran: parseFloat(document.getElementById('hydro-waktu').value),
                volume_tampungan: parseFloat(document.getElementById('hydro-volume').value)
            };
            result = await window.CalculatorAPI.calculateFlume(data);
        } else if (type === 'surveying') {
            data = {
                titik_awal_x: parseFloat(document.getElementById('surv-x').value),
                titik_awal_y: parseFloat(document.getElementById('surv-y').value),
                azimuth_awal: parseFloat(document.getElementById('surv-azimuth').value),
                points: [{ id: "P1", sudut_horizontal: 0, jarak: parseFloat(document.getElementById('surv-jarak').value) }]
            };
            result = await window.CalculatorAPI.calculatePolygon(data);
        }
        
        displayResultReadable(type, result);
        
    } catch (e) {
        alert("Gagal menghubungi server Python. Pastikan backend berjalan (http://127.0.0.1:8000). Error: " + e.message);
    } finally {
        btn.innerHTML = origText;
        btn.disabled = false;
    }
}

function displayResultReadable(type, data) {
    const tbody = document.getElementById('results-tbody');
    
    // Remove "Belum ada analisis" row if present
    if (tbody.innerHTML.includes('Belum ada analisis')) {
        tbody.innerHTML = '';
    }
    
    const time = new Date().toLocaleTimeString('id-ID', { hour: '2-digit', minute: '2-digit', second: '2-digit' });
    let labName = '';
    let detailsHtml = '';
    let statusText = '-';
    let statusClass = 'bg-surface-container text-on-surface-variant';
    
    if (type === 'asphalt') {
        labName = 'Aspal (Marshall)';
        detailsHtml = `
            <div class="grid grid-cols-2 gap-2 text-[13px]">
                <div><b>Stabilitas:</b> ${data.stabilitas} kN</div>
                <div><b>Flow:</b> ${data.flow} mm</div>
                <div><b>VIM:</b> ${data.vim}%</div>
                <div><b>VMA:</b> ${data.vma}%</div>
            </div>
        `;
        statusText = data.status || 'OK';
        statusClass = statusText.includes('Memenuhi') ? 'bg-[#e0e0ff] text-[#000080]' : 'bg-[#ffdad6] text-[#ba1a1a]';
    } 
    else if (type === 'structures') {
        labName = 'Struktur (Kuat Tekan)';
        detailsHtml = `
            <div class="grid grid-cols-2 gap-2 text-[13px]">
                <div><b>Kuat Tekan (Aktual):</b> ${data.kuat_tekan_aktual} MPa</div>
                <div><b>Kuat Tekan (28 Hari):</b> ${data.kuat_tekan_28_hari} MPa</div>
                <div><b>Faktor Koreksi:</b> ${data.faktor_koreksi}</div>
            </div>
        `;
        statusText = data.status || 'OK';
        statusClass = statusText === 'OK' ? 'bg-[#e0e0ff] text-[#000080]' : 'bg-[#ffdad6] text-[#ba1a1a]';
    }
    else if (type === 'soil') {
        labName = 'Mekanika Tanah (DCP)';
        detailsHtml = `
            <div class="text-[13px]">
                <b>Estimasi CBR:</b> <span class="text-primary font-bold">${data.cbr_estimasi}%</span>
            </div>
        `;
        statusText = 'Selesai';
        statusClass = 'bg-[#e0e0ff] text-[#000080]';
    }
    else if (type === 'hydraulics') {
        labName = 'Hidrolika (Flume Test)';
        detailsHtml = `
            <div class="grid grid-cols-2 gap-2 text-[13px]">
                <div><b>Debit Teoritis:</b> ${data.debit_teoritis} m³/s</div>
                <div><b>Debit Aktual:</b> ${data.debit_aktual} m³/s</div>
                <div class="col-span-2"><b>Koef. Debit (Cd):</b> ${data.koefisien_debit}</div>
            </div>
        `;
        statusText = data.status || 'OK';
        statusClass = statusText === 'Ideal' ? 'bg-[#e0e0ff] text-[#000080]' : 'bg-orange-100 text-orange-800';
    }
    else if (type === 'surveying') {
        labName = 'Ilmu Ukur Tanah (Polygon)';
        const p = data.points && data.points.length > 0 ? data.points[0] : {x: 0, y:0};
        detailsHtml = `
            <div class="grid grid-cols-2 gap-2 text-[13px]">
                <div><b>Total Jarak:</b> ${data.total_jarak} m</div>
                <div><b>Titik Baru:</b> (X: ${p.x}, Y: ${p.y})</div>
            </div>
        `;
        statusText = 'Selesai';
        statusClass = 'bg-[#e0e0ff] text-[#000080]';
    }

    const row = document.createElement('tr');
    row.className = 'border-b border-surface-container hover:bg-surface-container-low transition-colors bg-[#f6fbf3]';
    row.innerHTML = `
        <td class="p-xs pl-md font-medium text-xs">${time}</td>
        <td class="p-xs font-bold text-[#000080] text-sm">${labName}</td>
        <td class="p-xs py-2">${detailsHtml}</td>
        <td class="p-xs pr-md"><span class="px-2 py-1 rounded text-[11px] font-bold ${statusClass}">${statusText}</span></td>
    `;
    
    tbody.insertBefore(row, tbody.firstChild);
}
"""
inline_script = soup.new_tag("script")
inline_script.string = inline_js
body.append(inline_script)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(str(soup))
print("Rebuild complete")
