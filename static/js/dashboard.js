/** Dashboard JavaScript */

// Global data storage
let dashboardData = null;

// Initialize dashboard
document.addEventListener('DOMContentLoaded', async function() {
    await loadDashboardStats();
    setupEventListeners();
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

// Export for use in other scripts
window.CreatineDashboard = {
    dashboardData,
    loadDashboardStats,
    formatNumber,
    getValueColor,
    ChartUtils,
};
