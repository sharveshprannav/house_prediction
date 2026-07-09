// DOM Elements
const form = document.getElementById('prediction-form');
const bedroomsInput = document.getElementById('bedrooms');
const bathroomsInput = document.getElementById('bathrooms');
const livingRoomInput = document.getElementById('living_room');
const kitchenInput = document.getElementById('kitchen');
const areaInput = document.getElementById('area');

const predictBtn = document.getElementById('predict-btn');
const btnLoader = document.getElementById('btn-loader');
const loadingOverlay = document.getElementById('loading-overlay');
const resultCard = document.getElementById('result-card');
const priceDisplay = document.getElementById('price-display');

const alertBox = document.getElementById('alert-box');
const alertMessage = document.getElementById('alert-message');

// Summary pill elements
const summaryBeds = document.getElementById('summary-beds');
const summaryBaths = document.getElementById('summary-baths');
const summaryArea = document.getElementById('summary-area');

/**
 * Validates form inputs on client side.
 * Returns true if valid, false otherwise.
 */
function validateInputs() {
    let isValid = true;
    
    // Clear previous error messages
    document.querySelectorAll('.error-msg').forEach(el => {
        el.textContent = '';
        el.classList.remove('visible');
    });
    
    // 1. Bedrooms validation (must be positive integer, 1-10)
    const beds = Number(bedroomsInput.value);
    if (!bedroomsInput.value || isNaN(beds) || beds <= 0 || !Number.isInteger(beds)) {
        showFieldError('bedrooms', 'Please enter a valid number of bedrooms (1-10)');
        isValid = false;
    } else if (beds > 10) {
        showFieldError('bedrooms', 'Max limit is 10 bedrooms');
        isValid = false;
    }

    // 2. Bathrooms validation (must be positive number, e.g. 1, 1.5, etc., 1-8)
    const baths = Number(bathroomsInput.value);
    if (!bathroomsInput.value || isNaN(baths) || baths <= 0) {
        showFieldError('bathrooms', 'Please enter a valid number of bathrooms (1-8)');
        isValid = false;
    } else if (baths > 8) {
        showFieldError('bathrooms', 'Max limit is 8 bathrooms');
        isValid = false;
    }

    // 3. Living Room validation (must be positive integer, 1-5)
    const living = Number(livingRoomInput.value);
    if (!livingRoomInput.value || isNaN(living) || living <= 0 || !Number.isInteger(living)) {
        showFieldError('living_room', 'Please enter a valid number of living rooms (1-5)');
        isValid = false;
    } else if (living > 5) {
        showFieldError('living_room', 'Max limit is 5 living rooms');
        isValid = false;
    }

    // 4. Kitchen validation (must be positive integer, 1-3)
    const kitch = Number(kitchenInput.value);
    if (!kitchenInput.value || isNaN(kitch) || kitch <= 0 || !Number.isInteger(kitch)) {
        showFieldError('kitchen', 'Please enter a valid number of kitchens (1-3)');
        isValid = false;
    } else if (kitch > 3) {
        showFieldError('kitchen', 'Max limit is 3 kitchens');
        isValid = false;
    }

    // 5. Area validation (must be positive number, e.g. 100-20000)
    const areaVal = Number(areaInput.value);
    if (!areaInput.value || isNaN(areaVal) || areaVal <= 0) {
        showFieldError('area', 'Please enter a valid area size in square feet');
        isValid = false;
    } else if (areaVal < 100) {
        showFieldError('area', 'Minimum area is 100 sq.ft.');
        isValid = false;
    } else if (areaVal > 20000) {
        showFieldError('area', 'Maximum area is 20,000 sq.ft.');
        isValid = false;
    }

    return isValid;
}

/**
 * Displays error message under the specific input field.
 */
function showFieldError(fieldId, message) {
    const errorSpan = document.getElementById(`${fieldId}-error`);
    if (errorSpan) {
        errorSpan.textContent = message;
        errorSpan.classList.add('visible');
    }
}

/**
 * Handles predicted result submission to the Flask API.
 */
async function submitPrediction(event) {
    event.preventDefault();
    hideAlert();
    
    // Perform client validation
    if (!validateInputs()) {
        showAlert('Invalid Input! Please check the highlighted fields below.');
        return;
    }

    // Capture values
    const payload = {
        bedrooms: parseInt(bedroomsInput.value),
        bathrooms: parseFloat(bathroomsInput.value),
        living_room: parseInt(livingRoomInput.value),
        kitchen: parseInt(kitchenInput.value),
        area: parseFloat(areaInput.value)
    };

    // Show loading overlay & disabled button
    showLoading(true);

    // Artificial delay (800ms) for high-end feel & micro-animations
    await new Promise(resolve => setTimeout(resolve, 800));

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(payload)
        });

        const data = await response.json();

        if (response.ok && data.success) {
            // Populate dynamic pricing information
            priceDisplay.textContent = data.price_formatted;
            
            // Set dynamic summary text
            summaryBeds.textContent = payload.bedrooms;
            summaryBaths.textContent = payload.bathrooms;
            summaryArea.textContent = payload.area.toLocaleString();

            // Display the result card with transition
            resultCard.classList.add('active');
            
            // Smoothly scroll down to show the result card on mobile
            resultCard.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        } else {
            showAlert(data.error || 'Server error: Prediction failed.');
            resultCard.classList.remove('active');
        }
    } catch (err) {
        console.error(err);
        showAlert('Network error: Unable to connect to server. Check if Flask is running.');
        resultCard.classList.remove('active');
    } finally {
        showLoading(false);
    }
}

/**
 * Resets the entire prediction form and UI states.
 */
function resetForm() {
    form.reset();
    
    // Clear error tags
    document.querySelectorAll('.error-msg').forEach(el => {
        el.textContent = '';
        el.classList.remove('visible');
    });
    
    // Hide UI cards
    resultCard.classList.remove('active');
    hideAlert();
}

/**
 * Shows/Hides loading state spinners and overlays.
 */
function showLoading(isLoading) {
    if (isLoading) {
        predictBtn.disabled = true;
        predictBtn.style.opacity = '0.8';
        btnLoader.style.display = 'block';
        document.querySelector('.btn-text').style.opacity = '0';
        loadingOverlay.classList.add('active');
    } else {
        predictBtn.disabled = false;
        predictBtn.style.opacity = '1';
        btnLoader.style.display = 'none';
        document.querySelector('.btn-text').style.opacity = '1';
        loadingOverlay.classList.remove('active');
    }
}

/**
 * Shows custom alert block.
 */
function showAlert(message) {
    alertMessage.textContent = message;
    alertBox.classList.add('active');
    // Auto-dismiss after 6 seconds
    setTimeout(hideAlert, 6000);
}

/**
 * Hides custom alert block.
 */
function hideAlert() {
    alertBox.classList.remove('active');
}
