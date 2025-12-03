document.addEventListener('DOMContentLoaded', function () {
    // Auto-resize textarea
    const textarea = document.getElementById('input_text');
    if (textarea) {
        textarea.addEventListener('input', function () {
            this.style.height = 'auto';
            this.style.height = (this.scrollHeight) + 'px';
        });
    }

    // Smooth scroll to results if present
    const resultSection = document.getElementById('result-section');
    if (resultSection) {
        resultSection.scrollIntoView({ behavior: 'smooth', block: 'center' });
    }
});
