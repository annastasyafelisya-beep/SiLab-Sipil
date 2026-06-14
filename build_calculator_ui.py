import os
from bs4 import BeautifulSoup

file_path = r"d:/LAB TEKNIK SIPIL/Lab Sipil/Website/calculator.html"

with open(file_path, "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f, "html.parser")

main = soup.find("main")

# We will completely replace the contents of <main>
new_main_content = """
<!-- Left Side: Input Form -->
<section class="w-full lg:w-1/3 flex flex-col gap-md h-full overflow-y-auto pr-sm custom-scrollbar mb-4 lg:mb-0">
    <div class="bg-surface-container-lowest custom-border rounded-xl p-md flex flex-col gap-md">
        <div class="border-b border-outline-variant pb-sm">
            <h3 class="font-headline-md text-headline-md text-on-surface">Parameter Input</h3>
            <p class="font-body-sm text-body-sm text-on-surface-variant mt-1">Pilih jenis perhitungan lab:</p>
            <select id="calc-selector" class="w-full mt-2 bg-surface-container-low custom-border rounded px-sm py-2 font-body-md text-body-md focus:outline-none focus:border-primary transition-colors" onchange="changeCalculator()">
                <option value="asphalt">Jalan & Aspal (Marshall Test)</option>
                <option value="structures">Struktur & Bahan (Kuat Tekan)</option>
                <option value="soil">Mekanika Tanah (DCP)</option>
                <option value="hydraulics">Hidrolika (Flume Test)</option>
                <option value="surveying">Ilmu Ukur Tanah (Polygon)</option>
            </select>
        </div>

        <!-- FORM: ASPHALT -->
        <form id="form-asphalt" class="flex flex-col gap-md calc-form" onsubmit="event.preventDefault(); runAnalysis('asphalt');">
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-label-md text-on-surface">Berat Agregat (g)</label>
                <input id="asphalt-berat" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2" type="number" value="1200" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-label-md text-on-surface">Volume (cm³)</label>
                <input id="asphalt-volume" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2" type="number" value="550" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-label-md text-on-surface">Slump (mm)</label>
                <input id="asphalt-slump" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2" type="number" value="12" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-label-md text-on-surface">Beban Maksimum (kN)</label>
                <input id="asphalt-beban" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2" step="0.1" type="number" value="45.5" required/>
            </div>
            <button class="bg-[#000080] text-white font-label-md py-sm px-md rounded mt-sm hover:opacity-90 transition-colors submit-btn" type="submit">Jalankan Analisis Marshall</button>
        </form>

        <!-- FORM: STRUCTURES -->
        <form id="form-structures" class="flex flex-col gap-md calc-form hidden" onsubmit="event.preventDefault(); runAnalysis('structures');">
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-label-md text-on-surface">Diameter Silinder (mm)</label>
                <input id="struct-diameter" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2" type="number" value="150" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-label-md text-on-surface">Tinggi Silinder (mm)</label>
                <input id="struct-tinggi" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2" type="number" value="300" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-label-md text-on-surface">Beban Hancur (kN)</label>
                <input id="struct-beban" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2" step="0.1" type="number" value="350" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-label-md text-on-surface">Umur Beton (Hari)</label>
                <input id="struct-umur" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2" type="number" value="14" required/>
            </div>
            <button class="bg-[#000080] text-white font-label-md py-sm px-md rounded mt-sm hover:opacity-90 transition-colors submit-btn" type="submit">Jalankan Kuat Tekan</button>
        </form>

        <!-- FORM: SOIL -->
        <form id="form-soil" class="flex flex-col gap-md calc-form hidden" onsubmit="event.preventDefault(); runAnalysis('soil');">
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-label-md text-on-surface">Penetrasi per Tumbukan DCP (mm/blow)</label>
                <input id="soil-penetrasi" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2" step="0.1" type="number" value="15" required/>
            </div>
            <button class="bg-[#000080] text-white font-label-md py-sm px-md rounded mt-sm hover:opacity-90 transition-colors submit-btn" type="submit">Hitung CBR In-Situ</button>
        </form>

        <!-- FORM: HYDRAULICS -->
        <form id="form-hydraulics" class="flex flex-col gap-md calc-form hidden" onsubmit="event.preventDefault(); runAnalysis('hydraulics');">
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-label-md text-on-surface">Lebar Saluran (m)</label>
                <input id="hydro-lebar" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2" step="0.01" type="number" value="0.4" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-label-md text-on-surface">Kedalaman Air (m)</label>
                <input id="hydro-kedalaman" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2" step="0.01" type="number" value="0.3" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-label-md text-on-surface">Tinggi Pelimpah (m)</label>
                <input id="hydro-pelimpah" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2" step="0.01" type="number" value="0.15" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-label-md text-on-surface">Waktu Aliran (detik)</label>
                <input id="hydro-waktu" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2" step="0.1" type="number" value="10" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-label-md text-on-surface">Volume Tampungan (m³)</label>
                <input id="hydro-volume" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2" step="0.01" type="number" value="0.5" required/>
            </div>
            <button class="bg-[#000080] text-white font-label-md py-sm px-md rounded mt-sm hover:opacity-90 transition-colors submit-btn" type="submit">Analisis Flume Test</button>
        </form>
        
        <!-- FORM: SURVEYING -->
        <form id="form-surveying" class="flex flex-col gap-md calc-form hidden" onsubmit="event.preventDefault(); runAnalysis('surveying');">
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-label-md text-on-surface">Titik Awal X</label>
                <input id="surv-x" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2" type="number" value="1000" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-label-md text-on-surface">Titik Awal Y</label>
                <input id="surv-y" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2" type="number" value="1000" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-label-md text-on-surface">Azimuth Awal (°)</label>
                <input id="surv-azimuth" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2" type="number" value="90" required/>
            </div>
            <div class="flex flex-col gap-xs">
                <label class="font-label-md text-label-md text-on-surface">Jarak P1 (m)</label>
                <input id="surv-jarak" class="w-full bg-surface-container-lowest custom-border rounded px-sm py-2" type="number" value="50" required/>
            </div>
            <button class="bg-[#000080] text-white font-label-md py-sm px-md rounded mt-sm hover:opacity-90 transition-colors submit-btn" type="submit">Analisis Titik Poligon</button>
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
    <!-- Result Area -->
    <div class="bg-surface-container-lowest custom-border rounded-xl flex flex-col h-full shrink-0">
        <div class="p-sm bg-surface-container-low border-b border-outline-variant rounded-t-xl flex justify-between items-center">
            <h4 class="font-headline-sm text-headline-sm text-on-surface" id="result-title">Analysis Results</h4>
            <button onclick="document.getElementById('results-body').innerHTML='';" class="text-xs text-danger-red font-bold hover:underline">Clear</button>
        </div>
        <div class="flex-1 overflow-auto p-4 bg-surface-bright" id="results-container">
            <!-- Results will be injected here via JS -->
            <div id="results-body" class="space-y-4 font-label-md">
                <div class="text-on-surface-variant text-center mt-10">Pilih kalkulator dan jalankan analisis untuk melihat hasil.</div>
            </div>
        </div>
    </div>
</section>
"""

main.clear()
main.append(BeautifulSoup(new_main_content, "html.parser"))

# Now replace the inline script that was added before with a better one.
scripts = soup.find_all("script")
for s in scripts:
    if s.string and "runMarshallAnalysis" in s.string:
        s.decompose()

# Also we can add the new script at the end of body
body = soup.find("body")

inline_js = """
function changeCalculator() {
    const val = document.getElementById('calc-selector').value;
    document.querySelectorAll('.calc-form').forEach(form => form.classList.add('hidden'));
    document.getElementById('form-' + val).classList.remove('hidden');
    document.getElementById('result-title').innerText = "Analysis Results - " + val.toUpperCase();
}

async function runAnalysis(type) {
    const form = document.getElementById('form-' + type);
    const btn = form.querySelector('.submit-btn');
    const origText = btn.innerText;
    btn.innerHTML = '<span class="material-symbols-outlined align-middle mr-1 text-[18px] animate-spin">refresh</span> Processing...';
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
        
        displayResult(type, result);
        
    } catch (e) {
        alert("Gagal menghubungi server Python. Pastikan backend uvicorn berjalan (127.0.0.1:8000). Error: " + e.message);
    } finally {
        btn.innerHTML = origText;
        btn.disabled = false;
    }
}

function displayResult(type, data) {
    const container = document.getElementById('results-body');
    if (container.innerHTML.includes('Pilih kalkulator')) container.innerHTML = '';
    
    let html = `<div class="bg-surface-container-lowest p-4 rounded shadow-sm border border-outline-variant">
        <h5 class="font-bold text-primary mb-2 border-b border-outline-variant pb-1">${type.toUpperCase()} RESULTS</h5>
        <pre class="text-sm overflow-x-auto whitespace-pre-wrap">${JSON.stringify(data, null, 2)}</pre>
    </div>`;
    
    container.insertAdjacentHTML('afterbegin', html);
}
"""
inline_script = soup.new_tag("script")
inline_script.string = inline_js
body.append(inline_script)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(str(soup))
print("Rewrite complete")
