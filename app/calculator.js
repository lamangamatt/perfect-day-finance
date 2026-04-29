// Calculator functionality
document.addEventListener('DOMContentLoaded', function() {
    const loanAmountSlider = document.getElementById('loanAmount');
    const loanAmountDisplay = document.getElementById('loanAmountDisplay');
    const creditScoreSelect = document.getElementById('creditScore');
    const monthlyPaymentDisplay = document.getElementById('monthlyPayment');
    const aprDisplay = document.getElementById('aprDisplay');

    if (!loanAmountSlider) return; // Not on calculator page

    // Rate tiers based on credit score
    const rates = {
        excellent: 9.5,  // Prime + 1%
        good: 10.5,      // Prime + 2%
        fair: 11.5       // Prime + 3%
    };

    function formatNumber(num) {
        return num.toLocaleString('en-US');
    }

    function calculatePayment(principal, annualRate, years) {
        const monthlyRate = annualRate / 100 / 12;
        const numPayments = years * 12;
        
        if (monthlyRate === 0) {
            return principal / numPayments;
        }
        
        const payment = principal * (monthlyRate * Math.pow(1 + monthlyRate, numPayments)) 
                       / (Math.pow(1 + monthlyRate, numPayments) - 1);
        
        return Math.round(payment);
    }

    function updateCalculation() {
        const loanAmount = parseInt(loanAmountSlider.value);
        const creditTier = creditScoreSelect.value;
        const rate = rates[creditTier];
        
        const monthlyPayment = calculatePayment(loanAmount, rate, 20);
        
        loanAmountDisplay.textContent = formatNumber(loanAmount);
        monthlyPaymentDisplay.textContent = formatNumber(monthlyPayment);
        aprDisplay.textContent = rate.toFixed(1);
    }

    loanAmountSlider.addEventListener('input', updateCalculation);
    creditScoreSelect.addEventListener('change', updateCalculation);

    // Initial calculation
    updateCalculation();
});

// Mobile menu toggle
function toggleMobileMenu() {
    const navLinks = document.querySelector('.nav-links');
    navLinks.style.display = navLinks.style.display === 'flex' ? 'none' : 'flex';
}

// Smooth scrolling for anchor links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});
