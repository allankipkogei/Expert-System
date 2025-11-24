// Symptom definitions for different crops
const SYMPTOMS = {
    maize: [
        { id: 'yellow_streaks', name: 'Yellow streaks on leaves', icon: '' },
        { id: 'stunted_growth', name: 'Stunted growth', icon: '' },
        { id: 'yellowing_leaves', name: 'Yellowing leaves', icon: '' },
        { id: 'dead_heart', name: 'Dead heart', icon: '' },
        { id: 'gray_spots', name: 'Gray rectangular spots', icon: '' },
        { id: 'lesions_on_leaves', name: 'Lesions on leaves', icon: '' }
    ],
    beans: [
        { id: 'orange_pustules', name: 'Orange-brown pustules', icon: '' },
        { id: 'brown_lesions', name: 'Brown lesions', icon: '' },
        { id: 'sunken_spots', name: 'Sunken spots on pods', icon: '' },
        { id: 'angular_spots', name: 'Angular spots on leaves', icon: '' },
        { id: 'yellow_halo', name: 'Yellow halo around spots', icon: '' }
    ]
};

let selectedCrop = null;

// Initialize the application when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    initializeCropSelection();
    initializeDiagnoseButton();
});

function initializeCropSelection() {
    const cropButtons = document.querySelectorAll('.crop-btn');
    
    cropButtons.forEach(button => {
        button.addEventListener('click', function() {
            // Remove active class from all buttons
            cropButtons.forEach(btn => btn.classList.remove('active'));
            
            // Add active class to clicked button
            this.classList.add('active');
            
            // Set selected crop and load symptoms
            selectedCrop = this.dataset.crop;
            loadSymptoms(selectedCrop);
            
            // Enable diagnose button if it was disabled
            document.getElementById('diagnose-btn').disabled = false;
        });
    });
}

function loadSymptoms(cropType) {
    const container = document.getElementById('symptoms-container');
    const symptoms = SYMPTOMS[cropType] || [];
    
    if (symptoms.length === 0) {
        container.innerHTML = '<p class="instruction">No symptoms available for this crop.</p>';
        return;
    }
    
    container.innerHTML = symptoms.map(symptom => `
        <label class="checkbox-label">
            <input type="checkbox" name="symptoms" value="${symptom.id}">
            <span>${symptom.icon} ${symptom.name}</span>
        </label>
    `).join('');
}

function initializeDiagnoseButton() {
    const diagnoseBtn = document.getElementById('diagnose-btn');
    
    diagnoseBtn.addEventListener('click', async function() {
        if (!selectedCrop) {
            alert('Please select a crop type first.');
            return;
        }
        
        const symptoms = getSelectedSymptoms();
        const weather = getSelectedWeather();
        
        if (symptoms.length === 0) {
            alert('Please select at least one symptom.');
            return;
        }
        
        await performDiagnosis(selectedCrop, symptoms, weather);
    });
}

function getSelectedSymptoms() {
    const checkboxes = document.querySelectorAll('input[name="symptoms"]:checked');
    return Array.from(checkboxes).map(cb => cb.value);
}

function getSelectedWeather() {
    const checkboxes = document.querySelectorAll('input[name="weather"]:checked');
    return Array.from(checkboxes).map(cb => cb.value);
}

async function performDiagnosis(cropType, symptoms, weather) {
    const diagnoseBtn = document.getElementById('diagnose-btn');
    const resultsContainer = document.getElementById('results');
    
    // Show loading state
    diagnoseBtn.disabled = true;
    diagnoseBtn.textContent = 'Diagnosing...';
    resultsContainer.style.display = 'block';
    resultsContainer.innerHTML = `
        <div class="loading">
            <div class="spinner"></div>
            <p>Analyzing symptoms and generating diagnosis...</p>
            <p>This may take a few seconds</p>
        </div>
    `;
    
    try {
        const response = await fetch('/diagnose', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                crop_type: cropType,
                symptoms: symptoms,
                weather: weather
            })
        });
        
        const result = await response.json();
        
        if (result.success) {
            displayResults(result);
        } else {
            displayError(result.message);
        }
    } catch (error) {
        console.error('Diagnosis error:', error);
        displayError('Network error. Please check your connection and try again.');
    } finally {
        // Reset button state
        diagnoseBtn.disabled = false;
        diagnoseBtn.textContent = 'Diagnose Disease';
    }
}

function displayResults(result) {
    const resultsContainer = document.getElementById('results');
    const diagnosis = result.diagnosis;
    const explanation = result.explanation;
    
    let html = `
        <div class="diagnosis-result">
            <h3>Primary Diagnosis: ${diagnosis.disease_info.name}</h3>
            
            <div class="confidence-bar">
                <div class="confidence-fill" style="width: ${diagnosis.confidence * 100}%">
                    ${Math.round(diagnosis.confidence * 100)}% Confidence
                </div>
            </div>
            
            <div class="diagnosis-details">
                <h4>Symptoms Matched:</h4>
                <ul>
                    ${diagnosis.matched_symptoms.map(symptom => 
                        `<li>${getSymptomName(symptom)}</li>`
                    ).join('')}
                </ul>
                
                <h4>Recommended Treatment:</h4>
                <p>${diagnosis.disease_info.treatment}</p>
                
                <h4>Prevention Steps:</h4>
                <p>${diagnosis.disease_info.prevention}</p>
                
                <h4>Causes:</h4>
                <p>${diagnosis.disease_info.causes}</p>
            </div>
        </div>
    `;
    
    // Add alternative diagnoses if available
    if (result.alternative_diagnoses && result.alternative_diagnoses.length > 0) {
        html += `
            <div class="alternative-diagnoses">
                <h4>Alternative Diagnoses:</h4>
                ${result.alternative_diagnoses.map(alt => `
                    <div class="alternative-diagnosis">
                        <strong>${alt.disease_info.name}</strong> 
                        (${Math.round(alt.confidence * 100)}% confidence)
                    </div>
                `).join('')}
            </div>
        `;
    }
    
    // Add explanation section
    html += `
        <div class="explanation-section">
            <h4>How we reached this diagnosis:</h4>
            <p><strong>Rule Applied:</strong> ${diagnosis.rule_name}</p>
            <p><strong>Matched Symptoms:</strong> ${explanation.matched_facts.map(fact => getSymptomName(fact)).join(', ')}</p>
            <div><strong>Reasoning Path:</strong></div>
            <ul>
                ${explanation.reasoning_path.map(step => `<li>${step}</li>`).join('')}
            </ul>
        </div>
    `;
    
    resultsContainer.innerHTML = html;
}

function displayError(message) {
    const resultsContainer = document.getElementById('results');
    resultsContainer.innerHTML = `
        <div class="error-message">
            <h3>Diagnosis Failed</h3>
            <p>${message}</p>
            <p>Please try adjusting your symptoms or consult with an agricultural expert.</p>
        </div>
    `;
}

function getSymptomName(symptomId) {
    // Try to find symptom in maize
    let symptom = SYMPTOMS.maize.find(s => s.id === symptomId);
    if (symptom) return symptom.name;
    
    // Try to find symptom in beans
    symptom = SYMPTOMS.beans.find(s => s.id === symptomId);
    if (symptom) return symptom.name;
    
    // Return weather condition names
    const weatherNames = {
        'humid_weather': 'Humid Weather',
        'dry_weather': 'Dry Weather', 
        'wet_weather': 'Recent Rain',
        'hot_weather': 'Hot Temperature'
    };
    
    return weatherNames[symptomId] || symptomId;
}