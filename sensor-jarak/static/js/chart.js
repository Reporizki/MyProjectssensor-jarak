// Chart.js Line Chart untuk Sensor Jarak
let distanceChart;

// Inisialisasi chart saat halaman dimuat
document.addEventListener('DOMContentLoaded', function() {
    initChart();
});

function initChart() {
    const ctx = document.getElementById('distanceChart');
    
    if (ctx) {
        distanceChart = new Chart(ctx, {
            type: 'line',
            data: {
                labels: [], // Array kosong untuk label waktu
                datasets: [{
                    label: 'Jarak (cm)',
                    data: [], // Array kosong untuk data
                    borderColor: 'rgb(54, 162, 235)',
                    backgroundColor: 'rgba(54, 162, 235, 0.1)',
                    borderWidth: 2,
                    tension: 0.1,
                    fill: true,
                    pointRadius: 4,
                    pointHoverRadius: 6
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 500,
                        title: {
                            display: true,
                            text: 'Jarak (cm)'
                        }
                    },
                    x: {
                        title: {
                            display: true,
                            text: 'Waktu'
                        }
                    }
                },
                plugins: {
                    title: {
                        display: true,
                        text: 'Riwayat Pembacaan Sensor Jarak'
                    },
                    legend: {
                        display: true
                    }
                }
            }
        });
        
        // Set tinggi chart
        ctx.style.height = '400px';
    }
}

/**
 * Menambah titik data baru ke chart
 * @param {number} value - Nilai jarak dalam cm
 */
function addChartPoint(value) {
    if (!distanceChart) {
        console.error('Chart belum diinisialisasi');
        return;
    }
    
    // Buat label waktu sekarang
    const now = new Date();
    const timeLabel = now.toLocaleTimeString('id-ID', { 
        hour: '2-digit', 
        minute: '2-digit', 
        second: '2-digit' 
    });
    
    // Tambah data ke chart
    distanceChart.data.labels.push(timeLabel);
    distanceChart.data.datasets[0].data.push(value);
    
    // Jaga maksimal 20 titik
    if (distanceChart.data.labels.length > 20) {
        distanceChart.data.labels.shift(); // Hapus label pertama
        distanceChart.data.datasets[0].data.shift(); // Hapus data pertama
    }
    
    // Update chart
    distanceChart.update('none'); // 'none' untuk update tanpa animasi (lebih cepat)
}

/**
 * Reset chart (hapus semua data)
 */
function resetChart() {
    if (!distanceChart) return;
    
    distanceChart.data.labels = [];
    distanceChart.data.datasets[0].data = [];
    distanceChart.update();
}

/**
 * Fungsi untuk menambah titik dengan data lengkap (untuk kompatibilitas dengan template)
 * @param {object} data - Object berisi distance, status, recommendation
 */
function addPointToChart(data) {
    if (data && typeof data.distance === 'number') {
        addChartPoint(data.distance);
    }
}