// Contact Form Handler for Revision Book Store

// Check backend API status
async function checkBackendStatus() {
    const statusDiv = document.getElementById('apiStatus');
    const statusText = statusDiv.querySelector('.status-text');
    
    statusDiv.className = 'api-status checking';
    
    try {
        const response = await fetch('https://gcse-contact-backend.onrender.com/api/health', {
            method: 'GET',
            headers: { 'Content-Type': 'application/json' }
        });
        
        if (response.ok) {
            statusDiv.className = 'api-status online';
            statusText.textContent = 'âœ?Contact form is ready';
        } else {
            throw new Error('API not responding');
        }
    } catch (error) {
        statusDiv.className = 'api-status offline';
        statusText.textContent = 'âœ?Contact form offline - Deploy backend to Render';
        console.error('Backend status check failed:', error);
    }
}

// Check status on page load
checkBackendStatus();

// Recheck every 30 seconds
setInterval(checkBackendStatus, 30000);

// Contact form submission
document.getElementById('contactForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const name = document.getElementById('contactName').value;
    const email = document.getElementById('contactEmail').value;
    const message = document.getElementById('contactMessage').value;
    const statusDiv = document.getElementById('contactStatus');
    const submitBtn = this.querySelector('button[type="submit"]');
    
    submitBtn.disabled = true;
    submitBtn.textContent = 'Sending...';
    statusDiv.textContent = '';
    statusDiv.className = 'contact-status';
    
    try {
        const response = await fetch('https://gcse-contact-backend.onrender.com/api/contact', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ name, email, message })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            statusDiv.className = 'contact-status success';
            statusDiv.textContent = 'âœ?Message sent successfully! We will reply soon.';
            this.reset();
            // Recheck backend status
            checkBackendStatus();
        } else {
            throw new Error(data.error || 'Failed to send');
        }
    } catch (error) {
        statusDiv.className = 'contact-status error';
        statusDiv.textContent = 'âœ?Failed to send. Email us directly at drgdswfrgg@gmail.com';
        console.error('Error:', error);
    } finally {
        submitBtn.disabled = false;
        submitBtn.textContent = 'Send Message';
    }
});

