//Hide and show options panels
document.addEventListener('DOMContentLoaded', () => {
    // Select all toggle buttons
    const toggleButtons = document.querySelectorAll('.toggle-options-btn');

    // Verify that both elements exist before adding event listener
    if (toggleButtons.length > 0) {
        toggleButtons.forEach((toggleButton) => {
            toggleButton.addEventListener('click', (e) => {
                e.preventDefault(); // Form will not submit when button is clicked

            // 'd-none' in boostrap 5 -> display: none !important
            // Select fieldset next to the button and toggle its visibility
            const optionsFieldset = toggleButton.nextElementSibling;
            optionsFieldset.classList.toggle('d-none');
            
            // Change button text based on visibility of options
            if (optionsFieldset.classList.contains('d-none')) {
                toggleButton.textContent = 'v';
            } else {
                toggleButton.textContent = '^';
            }
            });
        });
    }
});