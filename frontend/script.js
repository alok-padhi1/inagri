// InAgri - Smart Crop Recommendation System JavaScript

const API_BASE_URL = 'http://localhost:8000/api/v1/crops';

// DOM Elements
const cropForm = document.getElementById('cropForm');
const loadingSpinner = document.getElementById('loadingSpinner');
const resultsDiv = document.getElementById('results');
const submitBtn = document.getElementById('submitBtn');

// Event Listeners
cropForm.addEventListener('submit', handleFormSubmit);

// Smooth scrolling functions
function scrollToRecommend() {
    document.getElementById('recommend').scrollIntoView({ 
        behavior: 'smooth' 
    });
}

function scrollToAbout() {
    document.getElementById('about').scrollIntoView({ 
        behavior: 'smooth' 
    });
}

// Form submission handler
async function handleFormSubmit(event) {
    event.preventDefault();
    
    // Show loading spinner
    showLoading(true);
    hideResults();
    
    try {
        // Get form data
        const formData = getFormData();
        
        // Validate form data
        if (!validateFormData(formData)) {
            throw new Error('Please check your input values');
        }
        
        // Make API call
        const response = await fetch(`${API_BASE_URL}/recommend/detailed`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });
        
        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || 'Failed to get recommendations');
        }
        
        const data = await response.json();
        
        // Display results
        displayResults(data);
        
    } catch (error) {
        console.error('Error:', error);
        showError(error.message);
    } finally {
        showLoading(false);
    }
}

// Get form data
function getFormData() {
    return {
        nitrogen: parseFloat(document.getElementById('nitrogen').value),
        phosphorus: parseFloat(document.getElementById('phosphorus').value),
        potassium: parseFloat(document.getElementById('potassium').value),
        temperature: parseFloat(document.getElementById('temperature').value),
        humidity: parseFloat(document.getElementById('humidity').value),
        ph: parseFloat(document.getElementById('ph').value),
        rainfall: parseFloat(document.getElementById('rainfall').value)
    };
}

// Validate form data
function validateFormData(data) {
    const ranges = {
        nitrogen: [0, 200],
        phosphorus: [0, 200],
        potassium: [0, 200],
        temperature: [0, 50],
        humidity: [0, 100],
        ph: [0, 14],
        rainfall: [0, 1000]
    };
    
    for (const [key, value] of Object.entries(data)) {
        const [min, max] = ranges[key];
        if (isNaN(value) || value < min || value > max) {
            showError(`${key} must be between ${min} and ${max}`);
            return false;
        }
    }
    
    return true;
}

// Display results
function displayResults(data) {
    const { recommendations, profit_estimates, crop_rotations, top_crop, top_confidence } = data;
    
    const resultsHTML = `
        <div class="fade-in">
            <!-- Top Recommendation -->
            <div class="result-card">
                <h3 class="text-success mb-3">
                    <i class="fas fa-trophy me-2"></i>
                    Top Recommendation
                </h3>
                <div class="recommendation-item">
                    <div class="d-flex justify-content-between align-items-center">
                        <h4 class="mb-0 text-capitalize">${top_crop}</h4>
                        <span class="badge bg-success confidence-badge">${top_confidence}</span>
                    </div>
                </div>
            </div>
            
            <!-- All Recommendations -->
            <div class="result-card">
                <h4 class="text-success mb-3">
                    <i class="fas fa-list me-2"></i>
                    All Recommendations
                </h4>
                ${recommendations.map((rec, index) => `
                    <div class="recommendation-item">
                        <div class="d-flex justify-content-between align-items-center">
                            <div>
                                <h5 class="mb-1 text-capitalize">${index + 1}. ${rec.crop}</h5>
                                <small class="text-muted">Confidence: ${rec.confidence}</small>
                            </div>
                            <div class="text-end">
                                <div class="progress" style="width: 100px; height: 8px;">
                                    <div class="progress-bar bg-success" style="width: ${rec.probability * 100}%"></div>
                                </div>
                                <small class="text-muted">${(rec.probability * 100).toFixed(1)}%</small>
                            </div>
                        </div>
                    </div>
                `).join('')}
            </div>
            
            <!-- Profit Estimates -->
            <div class="result-card">
                <h4 class="text-success mb-3">
                    <i class="fas fa-chart-line me-2"></i>
                    Profit Estimates (per acre)
                </h4>
                <div class="profit-table">
                    <table class="table table-hover mb-0">
                        <thead>
                            <tr>
                                <th>Crop</th>
                                <th>Cost</th>
                                <th>Yield</th>
                                <th>Price/kg</th>
                                <th>Revenue</th>
                                <th>Net Profit</th>
                                <th>Margin</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${profit_estimates.map(profit => `
                                <tr>
                                    <td class="text-capitalize fw-bold">${profit.crop}</td>
                                    <td>${profit.cost_per_acre}</td>
                                    <td>${profit.yield_kg}</td>
                                    <td>${profit.market_price_per_kg}</td>
                                    <td class="text-success fw-bold">${profit.revenue}</td>
                                    <td class="text-success fw-bold">${profit.net_profit}</td>
                                    <td>
                                        <span class="badge ${profit.profit_margin !== 'N/A' ? 'bg-success' : 'bg-secondary'}">
                                            ${profit.profit_margin}
                                        </span>
                                    </td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                </div>
            </div>
            
            <!-- Crop Rotation -->
            <div class="result-card">
                <h4 class="text-success mb-3">
                    <i class="fas fa-sync-alt me-2"></i>
                    Crop Rotation Suggestions
                </h4>
                <div class="row">
                    ${crop_rotations.map(rotation => `
                        <div class="col-md-6 mb-3">
                            <div class="card">
                                <div class="card-body">
                                    <h6 class="card-title text-capitalize">${rotation.current_crop}</h6>
                                    <p class="card-text text-muted">${rotation.recommended_next_crops}</p>
                                </div>
                            </div>
                        </div>
                    `).join('')}
                </div>
            </div>
            
            <!-- Action Buttons -->
            <div class="text-center mt-4">
                <button class="btn btn-success me-3" onclick="scrollToRecommend()">
                    <i class="fas fa-redo me-2"></i>
                    Try Again
                </button>
                <button class="btn btn-outline-success" onclick="printResults()">
                    <i class="fas fa-print me-2"></i>
                    Print Results
                </button>
            </div>
        </div>
    `;
    
    resultsDiv.innerHTML = resultsHTML;
    resultsDiv.style.display = 'block';
    
    // Scroll to results
    resultsDiv.scrollIntoView({ behavior: 'smooth' });
}

// Show loading spinner
function showLoading(show) {
    loadingSpinner.style.display = show ? 'block' : 'none';
    submitBtn.disabled = show;
    
    if (show) {
        submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Analyzing...';
    } else {
        submitBtn.innerHTML = '<i class="fas fa-search me-2"></i>Get Recommendation';
    }
}

// Hide results
function hideResults() {
    resultsDiv.style.display = 'none';
}

// Show error message
function showError(message) {
    const errorHTML = `
        <div class="alert alert-danger fade-in" role="alert">
            <i class="fas fa-exclamation-triangle me-2"></i>
            <strong>Error:</strong> ${message}
        </div>
    `;
    
    resultsDiv.innerHTML = errorHTML;
    resultsDiv.style.display = 'block';
    resultsDiv.scrollIntoView({ behavior: 'smooth' });
}

// Print results
function printResults() {
    const printContent = resultsDiv.innerHTML;
    const originalContent = document.body.innerHTML;
    
    document.body.innerHTML = `
        <div class="container mt-4">
            <h2 class="text-center mb-4">InAgri - Crop Recommendation Results</h2>
            ${printContent}
        </div>
    `;
    
    window.print();
    document.body.innerHTML = originalContent;
    
    // Re-attach event listeners
    cropForm.addEventListener('submit', handleFormSubmit);
}

// Initialize tooltips
document.addEventListener('DOMContentLoaded', function() {
    // Initialize Bootstrap tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // Add input validation feedback
    const inputs = document.querySelectorAll('input[type="number"]');
    inputs.forEach(input => {
        input.addEventListener('blur', function() {
            validateInput(this);
        });
    });
});

// Validate individual input
function validateInput(input) {
    const value = parseFloat(input.value);
    const min = parseFloat(input.min);
    const max = parseFloat(input.max);
    
    if (isNaN(value) || value < min || value > max) {
        input.classList.add('is-invalid');
        input.classList.remove('is-valid');
    } else {
        input.classList.add('is-valid');
        input.classList.remove('is-invalid');
    }
}

// Health check function
async function checkAPIHealth() {
    try {
        const response = await fetch(`${API_BASE_URL}/health`);
        const data = await response.json();
        console.log('API Health:', data);
        return data.status === 'healthy';
    } catch (error) {
        console.error('API Health Check Failed:', error);
        return false;
    }
}

// Check API health on page load
window.addEventListener('load', async function() {
    const isHealthy = await checkAPIHealth();
    if (!isHealthy) {
        console.warn('API is not responding. Please check if the backend server is running.');
    }
});