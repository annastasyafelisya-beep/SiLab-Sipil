import os
from bs4 import BeautifulSoup

file_path = r"d:/LAB TEKNIK SIPIL/Lab Sipil/Website/calculator.html"

with open(file_path, "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f, "html.parser")

# Find the form
form = soup.find("form")
if form:
    form["id"] = "marshall-form"
    form["onsubmit"] = "event.preventDefault(); runMarshallAnalysis();"

    # Add IDs to inputs based on order (Berat Agregat, Volume, Slump, Beban Maksimum, Suhu)
    inputs = form.find_all("input")
    if len(inputs) >= 5:
        inputs[0]["id"] = "input-berat"
        inputs[1]["id"] = "input-volume"
        inputs[2]["id"] = "input-slump"
        inputs[3]["id"] = "input-beban"
        inputs[4]["id"] = "input-suhu"

# Add api.js script and inline script to the bottom of the body
body = soup.find("body")
if body:
    # Add api.js
    api_script = soup.new_tag("script", src="js/api.js")
    body.append(api_script)
    
    # Add inline integration logic
    inline_js = """
    async function runMarshallAnalysis() {
        const berat = parseFloat(document.getElementById('input-berat').value);
        const volume = parseFloat(document.getElementById('input-volume').value);
        const slump = parseFloat(document.getElementById('input-slump').value);
        const beban = parseFloat(document.getElementById('input-beban').value);
        
        try {
            // Indicate loading state
            const btn = document.querySelector('#marshall-form button[type="submit"]');
            const originalText = btn.innerHTML;
            btn.innerHTML = '<span class="material-symbols-outlined align-middle mr-1 text-[18px] animate-spin">refresh</span> Processing...';
            btn.disabled = true;
            
            // Call Backend
            const result = await window.CalculatorAPI.calculateMarshall({
                berat_agregat: berat,
                volume: volume,
                slump: slump,
                beban_maksimum: beban
            });
            
            // Revert button
            btn.innerHTML = originalText;
            btn.disabled = false;
            
            // Update Table dynamically
            const tbody = document.querySelector('tbody');
            const newRow = document.createElement('tr');
            newRow.className = 'border-b border-surface-container hover:bg-surface-container-low transition-colors bg-[#e8f5e9]';
            
            const statusClass = result.status === 'Memenuhi Spesifikasi' ? 'bg-[#e0e0ff] text-[#000080]' : 'bg-[#ffdad6] text-[#ba1a1a]';
            
            newRow.innerHTML = `
                <td class="p-xs pl-md font-medium text-primary">NEW-TEST</td>
                <td class="p-xs font-bold text-primary">${5.0}</td>
                <td class="p-xs font-bold text-primary">${result.stabilitas}</td>
                <td class="p-xs font-bold text-primary">${result.flow}</td>
                <td class="p-xs font-bold text-primary">${result.mq}</td>
                <td class="p-xs pr-md"><span class="px-2 py-0.5 rounded text-[10px] font-bold ${statusClass}">${result.status}</span></td>
            `;
            
            tbody.insertBefore(newRow, tbody.firstChild);
            
            // In a real scenario, we'd also update the chart here using Chart.js based on result.chart_data
            alert("Analisis Berhasil! Hasil telah ditambahkan ke tabel.");
            
        } catch (error) {
            alert("Gagal menghubungi server backend. Pastikan server FastAPI sedang berjalan.");
            console.error(error);
        }
    }
    """
    inline_script = soup.new_tag("script")
    inline_script.string = inline_js
    body.append(inline_script)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(str(soup))
    
print("Updated calculator.html with API logic")
