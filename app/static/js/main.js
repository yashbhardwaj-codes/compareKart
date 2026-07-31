document.addEventListener('DOMContentLoaded', function() {
    // Auto-dismiss alert messages after 5 seconds
    const alerts = document.querySelectorAll('.alert:not(.alert-permanent)');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            // Smooth bootstrap fade-out
            alert.classList.add('fade');
            setTimeout(function() {
                alert.remove();
            }, 150);
        }, 5000);
    });

    // Confirmation for Delete actions
    const deleteForms = document.querySelectorAll('.delete-confirm-form');
    deleteForms.forEach(function(form) {
        form.addEventListener('submit', function(e) {
            const productName = this.getAttribute('data-product-name') || 'this product';
            const confirmed = confirm(`Are you sure you want to delete ${productName}? This will also delete all associated store prices.`);
            if (!confirmed) {
                e.preventDefault();
            }
        });
    });

    // Dynamically calculate price difference in the compare table if needed
    const priceRows = document.querySelectorAll('.compare-price-row');
    if (priceRows.length > 1) {
        const lowestPrice = parseFloat(priceRows[0].getAttribute('data-price'));
        priceRows.forEach(function(row, index) {
            if (index > 0) {
                const currentPrice = parseFloat(row.getAttribute('data-price'));
                const diff = currentPrice - lowestPrice;
                const percentage = ((diff / lowestPrice) * 100).toFixed(0);
                const diffCell = row.querySelector('.price-diff-badge');
                if (diffCell) {
                    diffCell.textContent = `+${percentage}% higher`;
                }
            }
        });
    }
});
