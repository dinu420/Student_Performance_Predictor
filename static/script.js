document.addEventListener('DOMContentLoaded', function() {
    const performanceForm = document.querySelector('form');
    const loadingDiv = document.getElementById('loading');
    const submitBtn = document.querySelector('button[type="submit"]');

    if (performanceForm) {
        performanceForm.addEventListener('submit', function(e) {

            e.preventDefault();

            
            if (loadingDiv) {
                loadingDiv.style.display = 'flex'; 
            }
            
            
            if (submitBtn) {
                submitBtn.innerText = "Analyzing...";
                submitBtn.style.opacity = "0.5";
                submitBtn.disabled = true; 
            }

            console.log("Spinner is visible. Waiting 500ms before sending to Flask...");

            
            setTimeout(() => {
                performanceForm.submit();
            }, 500); 
        });
    }
});