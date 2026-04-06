/** Dashboard JavaScript */

// Global data storage
let dashboardData = null;
let imageZoomEscapeBound = false;

// Initialize dashboard
document.addEventListener('DOMContentLoaded', async function() {
    await loadDashboardStats();
    setupEventListeners();
    setupImageZoom();
});

// Load dashboard statistics
async function loadDashboardStats() {
    try {
        const response = await fetch('/api/stats');
        if (response.ok) {
            dashboardData = await response.json();
            console.log('Dashboard stats loaded:', dashboardData);
        }
    } catch (error) {
        console.error('Error loading dashboard stats:', error);
    }
}

// Setup event listeners
function setupEventListeners() {
    // Filter application is handled in visualizations.html
}

// Utility function to format numbers
function formatNumber(num, decimals = 2) {
    return Number(num).toFixed(decimals);
}

// Utility function to get color based on value
function getValueColor(value, type = 'default') {
    if (type === 'effect') {
        if (value >= 0.8) return 'text-success';
        if (value >= 0.5) return 'text-warning';
        return 'text-secondary';
    }
    if (type === 'performance') {
        if (value > 0) return 'text-success';
        if (value < 0) return 'text-danger';
        return 'text-secondary';
    }
    return '';
}

// Chart rendering utilities (for future expansion)
const ChartUtils = {
    // Bar chart data formatter
    formatBarChartData: function(stats, metric) {
        const groups = Object.keys(stats.group_stats);
        return groups.map(group => ({
            label: group,
            value: stats.group_stats[group][`${metric}_mean`] || 0,
            error: stats.group_stats[group][`${metric}_std`] || 0,
        }));
    },

    // Line chart data formatter
    formatLineChartData: function(data, xKey, yKeys) {
        return {
            x: data.map(d => d[xKey]),
            series: yKeys.map(key => ({
                name: key,
                data: data.map(d => d[key]),
            })),
        };
    },
};

// Image zoom functionality (overlay hidden until image is clicked)
function setupImageZoom() {
    const images = document.querySelectorAll('img.zoom-image:not([data-zoom-init])');

    images.forEach(img => {
        img.dataset.zoomInit = '1';
        // Create zoom overlay — keep hidden until click (do not set display:flex here)
        const overlay = document.createElement('div');
        overlay.className = 'zoom-overlay';
        overlay.style.display = 'none';
        overlay.style.position = 'fixed';
        overlay.style.top = '0';
        overlay.style.left = '0';
        overlay.style.width = '100%';
        overlay.style.height = '100%';
        overlay.style.backgroundColor = 'rgba(0, 0, 0, 0.9)';
        overlay.style.zIndex = '9999';
        overlay.style.cursor = 'zoom-out';
        overlay.style.alignItems = 'center';
        overlay.style.justifyContent = 'center';

        // Zoom image container
        const zoomContainer = document.createElement('div');
        zoomContainer.style.position = 'relative';
        zoomContainer.style.maxWidth = '90%';
        zoomContainer.style.maxHeight = '90%';

        const zoomImg = document.createElement('img');
        zoomImg.src = img.src;
        zoomImg.style.maxWidth = '100%';
        zoomImg.style.maxHeight = '90vh';
        zoomImg.style.cursor = 'zoom-out';

        // Close button
        const closeBtn = document.createElement('button');
        closeBtn.innerHTML = '&times;';
        closeBtn.style.position = 'absolute';
        closeBtn.style.top = '20px';
        closeBtn.style.right = '20px';
        closeBtn.style.background = 'white';
        closeBtn.style.border = 'none';
        closeBtn.style.borderRadius = '50%';
        closeBtn.style.width = '40px';
        closeBtn.style.height = '40px';
        closeBtn.style.fontSize = '24px';
        closeBtn.style.cursor = 'pointer';
        closeBtn.style.display = 'flex';
        closeBtn.style.alignItems = 'center';
        closeBtn.style.justifyContent = 'center';
        closeBtn.style.color = '#333';
        closeBtn.style.boxShadow = '0 2px 10px rgba(0,0,0,0.3)';

        closeBtn.addEventListener('click', function() {
            overlay.style.display = 'none';
        });

        // Close on clicking outside image
        overlay.addEventListener('click', function(e) {
            if (e.target === overlay) {
                overlay.style.display = 'none';
            }
        });

        zoomContainer.appendChild(zoomImg);
        zoomContainer.appendChild(closeBtn);
        overlay.appendChild(zoomContainer);
        document.body.appendChild(overlay);

        // Click image to open zoom
        img.addEventListener('click', function() {
            overlay.style.display = 'flex';
        });
    });

    if (!imageZoomEscapeBound && images.length) {
        imageZoomEscapeBound = true;
        document.addEventListener('keydown', function(e) {
            if (e.key !== 'Escape') return;
            document.querySelectorAll('.zoom-overlay').forEach(function(el) {
                if (el.style.display === 'flex') el.style.display = 'none';
            });
        });
    }
}

// Export for use in other scripts
window.CreatineDashboard = {
    dashboardData,
    loadDashboardStats,
    formatNumber,
    getValueColor,
    ChartUtils,
    setupImageZoom,
};
