/** ML Tool JavaScript */

// Global model reference
let mlModel = null;

// Initialize ML tool
document.addEventListener('DOMContentLoaded', function() {
    setupEventListeners();
});

// Setup event listeners
function setupEventListeners() {
    // Calculate button handler is in ml_tool.html
}

// Calculate prediction
async function calculatePrediction(age, gender, target) {
    try {
        const response = await fetch('/api/ml-predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ age, gender, target }),
        });

        if (!response.ok) {
            throw new Error('Failed to calculate prediction');
        }

        return await response.json();
    } catch (error) {
        console.error('Error calculating prediction:', error);
        throw error;
    }
}

// Format outcome for display
function formatOutcome(key, value) {
    const metricNames = {
        bench_press_change_kg: 'Bench Press',
        squat_change_kg: 'Squat',
        repetitions_bench_change: 'Bench Reps',
        memory_score_change: 'Memory Score',
        reaction_time_pct_faster: 'Reaction Time',
    };

    const sign = value >= 0 ? '+' : '';
    return {
        name: metricNames[key] || key,
        value: `${sign}${value.toFixed(2)}`,
        positive: value > 0,
    };
}

// Export for use in other scripts
window.MLTool = {
    calculatePrediction,
    formatOutcome,
};
