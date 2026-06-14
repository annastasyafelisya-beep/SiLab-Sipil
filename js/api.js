// Base URL for the FastAPI Backend
const API_BASE_URL = "http://127.0.0.1:8000/api";

const CalculatorAPI = {
    async calculateMarshall(data) {
        const response = await fetch(`${API_BASE_URL}/calculator/asphalt/marshall`, {
            method: "POST", headers: { "Content-Type": "application/json" },
            body: JSON.stringify(data)
        });
        if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
        return await response.json();
    },

    async calculateKuatTekan(data) {
        const response = await fetch(`${API_BASE_URL}/calculator/structures/kuat-tekan`, {
            method: "POST", headers: { "Content-Type": "application/json" },
            body: JSON.stringify(data)
        });
        if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
        return await response.json();
    },

    async calculateDCP(data) {
        const response = await fetch(`${API_BASE_URL}/calculator/soil/dcp`, {
            method: "POST", headers: { "Content-Type": "application/json" },
            body: JSON.stringify(data)
        });
        if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
        return await response.json();
    },

    async calculateFlume(data) {
        const response = await fetch(`${API_BASE_URL}/calculator/hydraulics/flume-test`, {
            method: "POST", headers: { "Content-Type": "application/json" },
            body: JSON.stringify(data)
        });
        if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
        return await response.json();
    },

    async calculatePolygon(data) {
        const response = await fetch(`${API_BASE_URL}/calculator/surveying/polygon`, {
            method: "POST", headers: { "Content-Type": "application/json" },
            body: JSON.stringify(data)
        });
        if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
        return await response.json();
    }
};

const DriveAPI = {
    async fetchModules(folderId = null) {
        let url = `${API_BASE_URL}/drive/modules`;
        if (folderId) {
            url += `?folder_id=${folderId}`;
        }
        const response = await fetch(url);
        if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
        return await response.json();
    },
    async fetchStandards(folderId = null) {
        let url = `${API_BASE_URL}/drive/standards`;
        if (folderId) {
            url += `?folder_id=${folderId}`;
        }
        const response = await fetch(url);
        if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
        return await response.json();
    }
};

window.CalculatorAPI = CalculatorAPI;
window.DriveAPI = DriveAPI;
