// Quiz functionality and enhancements
document.addEventListener('DOMContentLoaded', function() {
    // Add animation class to quiz form
    const quizForm = document.getElementById('quizForm');
    if (quizForm) {
        quizForm.classList.add('quiz-transition');
    }

    // Enhanced radio button interactions
    const radioButtons = document.querySelectorAll('input[name="answer"]');
    const labels = document.querySelectorAll('.hover-option');
    
    // Add click handlers to labels for better UX
    labels.forEach((label, index) => {
        label.addEventListener('click', function() {
            // Remove active class from all labels
            labels.forEach(l => l.classList.remove('active'));
            
            // Add active class to clicked label
            this.classList.add('active');
            
            // Check corresponding radio button
            const radioId = this.getAttribute('for');
            const radio = document.getElementById(radioId);
            if (radio) {
                radio.checked = true;
            }
        });
    });

    // Add keyboard navigation
    radioButtons.forEach((radio, index) => {
        radio.addEventListener('keydown', function(e) {
            if (e.key === 'ArrowDown' || e.key === 'ArrowRight') {
                e.preventDefault();
                const nextIndex = (index + 1) % radioButtons.length;
                radioButtons[nextIndex].focus();
                radioButtons[nextIndex].checked = true;
                updateLabelStates();
            } else if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') {
                e.preventDefault();
                const prevIndex = (index - 1 + radioButtons.length) % radioButtons.length;
                radioButtons[prevIndex].focus();
                radioButtons[prevIndex].checked = true;
                updateLabelStates();
            }
        });
    });

    // Update label states based on radio selection
    function updateLabelStates() {
        labels.forEach((label, index) => {
            label.classList.remove('active');
            if (radioButtons[index].checked) {
                label.classList.add('active');
            }
        });
    }

    // Auto-submit prevention (add confirmation for accidental clicks)
    const submitButton = quizForm?.querySelector('button[type="submit"]');
    if (submitButton) {
        submitButton.addEventListener('click', function(e) {
            const checkedRadio = document.querySelector('input[name="answer"]:checked');
            if (!checkedRadio) {
                e.preventDefault();
                alert('Please select an answer before continuing.');
                return;
            }

            // Add loading state
            this.innerHTML = '<i class="fas fa-spinner fa-spin me-1"></i>Loading...';
            this.disabled = true;
            
            // Allow form submission to proceed
            setTimeout(() => {
                quizForm.submit();
            }, 500);
        });
    }

    // Add progress bar animation
    const progressBar = document.querySelector('.progress-bar');
    if (progressBar) {
        const targetWidth = progressBar.style.width;
        progressBar.style.width = '0%';
        setTimeout(() => {
            progressBar.style.width = targetWidth;
        }, 300);
    }

    // Add focus management for accessibility
    const firstRadio = document.querySelector('input[name="answer"]');
    if (firstRadio && !document.querySelector('input[name="answer"]:checked')) {
        firstRadio.focus();
    }

    // Add timer display (optional enhancement)
    let startTime = Date.now();
    const timerDisplay = document.createElement('div');
    timerDisplay.className = 'text-muted small text-center mt-3';
    timerDisplay.innerHTML = '<i class="fas fa-clock me-1"></i>Time: <span id="timer">00:00</span>';
    
    if (quizForm) {
        quizForm.appendChild(timerDisplay);
        
        const timerSpan = document.getElementById('timer');
        const updateTimer = () => {
            const elapsed = Math.floor((Date.now() - startTime) / 1000);
            const minutes = Math.floor(elapsed / 60);
            const seconds = elapsed % 60;
            timerSpan.textContent = `${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}`;
        };
        
        setInterval(updateTimer, 1000);
        updateTimer();
    }

    // Add smooth scrolling to top after question change
    window.scrollTo({ top: 0, behavior: 'smooth' });
});

// Utility function for form validation
function validateQuizForm() {
    const checkedRadio = document.querySelector('input[name="answer"]:checked');
    return checkedRadio !== null;
}

// Add confirmation for quiz restart
document.addEventListener('click', function(e) {
    if (e.target.closest('a[href*="restart_quiz"]')) {
        if (!confirm('Are you sure you want to restart the quiz? Your current progress will be lost.')) {
            e.preventDefault();
        }
    }
});
