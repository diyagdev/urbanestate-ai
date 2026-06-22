// UrbanEstate AI - Main JavaScript File

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
});

function initializeApp() {
    // Initialize tooltips
    initializeTooltips();
    
    // Initialize search functionality
    initializeSearch();
    
    // Initialize map if present
    if (document.getElementById('map')) {
        initializeMap();
    }
    
    // Initialize form validations
    initializeFormValidations();
    
    // Initialize property filters
    initializePropertyFilters();
    
    // Initialize image gallery
    initializeImageGallery();
    
    // Initialize smooth scrolling
    initializeSmoothScroll();
}

// Bootstrap Tooltips
function initializeTooltips() {
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

// Search Functionality
function initializeSearch() {
    const searchInput = document.getElementById('searchInput');
    const searchResults = document.getElementById('searchResults');
    
    if (searchInput) {
        let searchTimeout;
        
        searchInput.addEventListener('input', function() {
            clearTimeout(searchTimeout);
            const query = this.value.trim();
            
            if (query.length < 2) {
                hideSearchResults();
                return;
            }
            
            searchTimeout = setTimeout(() => {
                performSearch(query);
            }, 300);
        });
        
        // Hide search results when clicking outside
        document.addEventListener('click', function(e) {
            if (!searchInput.contains(e.target) && !searchResults.contains(e.target)) {
                hideSearchResults();
            }
        });
    }
}

function performSearch(query) {
    fetch(`/api/search?q=${encodeURIComponent(query)}`)
        .then(response => response.json())
        .then(data => {
            displaySearchResults(data);
        })
        .catch(error => {
            console.error('Search error:', error);
        });
}

function displaySearchResults(results) {
    const searchResults = document.getElementById('searchResults');
    if (!searchResults) return;
    
    if (results.length === 0) {
        searchResults.innerHTML = '<div class="p-3 text-muted">No results found</div>';
    } else {
        const html = results.map(property => `
            <div class="p-3 border-bottom search-result-item" onclick="window.location.href='/property/${property.id}'">
                <div class="d-flex justify-content-between">
                    <div>
                        <h6 class="mb-1">${property.title}</h6>
                        <small class="text-muted">${property.address}, ${property.city}</small>
                    </div>
                    <div class="text-end">
                        <strong class="text-primary">$${property.price.toLocaleString()}</strong>
                    </div>
                </div>
            </div>
        `).join('');
        
        searchResults.innerHTML = html;
    }
    
    searchResults.style.display = 'block';
}

function hideSearchResults() {
    const searchResults = document.getElementById('searchResults');
    if (searchResults) {
        searchResults.style.display = 'none';
    }
}

// Map Initialization
function initializeMap() {
    // This would be initialized with actual map data
    console.log('Map initialization placeholder');
}

// Form Validations
function initializeFormValidations() {
    // Password confirmation validation
    const password = document.getElementById('password');
    const confirmPassword = document.getElementById('confirm_password');
    
    if (password && confirmPassword) {
        confirmPassword.addEventListener('input', function() {
            if (password.value !== this.value) {
                this.setCustomValidity('Passwords do not match');
            } else {
                this.setCustomValidity('');
            }
        });
    }
    
    // Email validation
    const emailInputs = document.querySelectorAll('input[type="email"]');
    emailInputs.forEach(input => {
        input.addEventListener('blur', function() {
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (this.value && !emailRegex.test(this.value)) {
                this.setCustomValidity('Please enter a valid email address');
            } else {
                this.setCustomValidity('');
            }
        });
    });
}

// Property Filters
function initializePropertyFilters() {
    const filterForm = document.getElementById('propertyFilters');
    const resetBtn = document.getElementById('resetFilters');
    
    if (filterForm) {
        filterForm.addEventListener('change', function() {
            // Auto-submit form on filter change
            this.submit();
        });
    }
    
    if (resetBtn) {
        resetBtn.addEventListener('click', function() {
            const form = document.getElementById('propertyFilters');
            if (form) {
                form.reset();
                form.submit();
            }
        });
    }
}

// Image Gallery
function initializeImageGallery() {
    const galleryImages = document.querySelectorAll('.property-gallery img');
    
    galleryImages.forEach(img => {
        img.addEventListener('click', function() {
            openImageModal(this.src);
        });
    });
}

function openImageModal(imageSrc) {
    // Create modal dynamically
    const modal = document.createElement('div');
    modal.className = 'modal fade';
    modal.innerHTML = `
        <div class="modal-dialog modal-lg modal-dialog-centered">
            <div class="modal-content">
                <div class="modal-body p-0">
                    <img src="${imageSrc}" class="img-fluid" alt="Property Image">
                </div>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
    
    const bootstrapModal = new bootstrap.Modal(modal);
    bootstrapModal.show();
    
    modal.addEventListener('hidden.bs.modal', function() {
        document.body.removeChild(modal);
    });
}

// Smooth Scrolling
function initializeSmoothScroll() {
    const links = document.querySelectorAll('a[href^="#"]');
    
    links.forEach(link => {
        link.addEventListener('click', function(e) {
            const targetId = this.getAttribute('href');
            
            if (targetId === '#') return;
            
            const targetElement = document.querySelector(targetId);
            
            if (targetElement) {
                e.preventDefault();
                targetElement.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
}

// Utility Functions
function formatCurrency(amount) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(amount);
}

function formatDate(date) {
    return new Intl.DateTimeFormat('en-US', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
    }).format(new Date(date));
}

function showAlert(message, type = 'info') {
    const alertContainer = document.getElementById('alertContainer') || createAlertContainer();
    
    const alert = document.createElement('div');
    alert.className = `alert alert-${type} alert-dismissible fade show`;
    alert.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    alertContainer.appendChild(alert);
    
    // Auto-dismiss after 5 seconds
    setTimeout(() => {
        if (alert.parentNode) {
            alert.remove();
        }
    }, 5000);
}

function createAlertContainer() {
    const container = document.createElement('div');
    container.id = 'alertContainer';
    container.className = 'position-fixed top-0 end-0 p-3';
    container.style.zIndex = '1050';
    document.body.appendChild(container);
    return container;
}

// Loading States
function showLoading(element) {
    element.disabled = true;
    element.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Loading...';
}

function hideLoading(element, originalText) {
    element.disabled = false;
    element.innerHTML = originalText;
}

// AJAX Helper
function makeRequest(url, options = {}) {
    const defaultOptions = {
        headers: {
            'Content-Type': 'application/json',
        },
    };
    
    const finalOptions = { ...defaultOptions, ...options };
    
    return fetch(url, finalOptions)
        .then(response => {
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            return response.json();
        });
}

// Property Inquiry
function submitInquiry(propertyId) {
    const form = document.getElementById(`inquiryForm-${propertyId}`);
    const submitBtn = form.querySelector('button[type="submit"]');
    const message = form.querySelector('textarea[name="message"]').value;
    
    if (!message.trim()) {
        showAlert('Please enter a message', 'warning');
        return;
    }
    
    showLoading(submitBtn);
    
    makeRequest(`/property/inquire/${propertyId}`, {
        method: 'POST',
        body: JSON.stringify({ message })
    })
    .then(data => {
        showAlert('Inquiry sent successfully!', 'success');
        form.reset();
    })
    .catch(error => {
        console.error('Inquiry error:', error);
        showAlert('Failed to send inquiry. Please try again.', 'danger');
    })
    .finally(() => {
        hideLoading(submitBtn, 'Send Inquiry');
    });
}

// Print Property Details
function printProperty() {
    window.print();
}

// Share Property
function shareProperty(propertyUrl, propertyTitle) {
    if (navigator.share) {
        navigator.share({
            title: propertyTitle,
            url: propertyUrl
        }).catch(err => console.log('Error sharing:', err));
    } else {
        // Fallback: copy to clipboard
        navigator.clipboard.writeText(propertyUrl).then(() => {
            showAlert('Property link copied to clipboard!', 'success');
        });
    }
}

// Initialize on page load
window.addEventListener('load', function() {
    // Hide loading spinner if present
    const loadingSpinner = document.getElementById('loadingSpinner');
    if (loadingSpinner) {
        loadingSpinner.style.display = 'none';
    }
});

// Handle page visibility changes
document.addEventListener('visibilitychange', function() {
    if (document.visibilityState === 'visible') {
        // Page is now visible, refresh data if needed
        console.log('Page is visible');
    }
});

// Error handling
window.addEventListener('error', function(e) {
    console.error('JavaScript error:', e.error);
    // You could send this to an error tracking service
});

// Performance monitoring
window.addEventListener('load', function() {
    if (window.performance && window.performance.timing) {
        const loadTime = window.performance.timing.loadEventEnd - window.performance.timing.navigationStart;
        console.log(`Page load time: ${loadTime}ms`);
    }
});
