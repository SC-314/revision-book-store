// Contact Form Handler for Revision Book Store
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
        const response = await fetch('https://gcse-contact-api.onrender.com/api/contact', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ name, email, message })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            statusDiv.className = 'contact-status success';
            statusDiv.textContent = '✓ Message sent successfully! We will reply soon.';
            this.reset();
        } else {
            throw new Error(data.error || 'Failed to send');
        }
    } catch (error) {
        statusDiv.className = 'contact-status error';
        statusDiv.textContent = '✗ Failed to send. Email us directly at drgdswfrgg@gmail.com';
        console.error('Error:', error);
    } finally {
        submitBtn.disabled = false;
        submitBtn.textContent = 'Send Message';
    }
});
