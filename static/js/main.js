// main.js — students will add JavaScript here as features are built

// Video modal functionality
document.addEventListener('DOMContentLoaded', function() {
    const modal = document.getElementById('video-modal');
    const videoIframe = document.getElementById('modal-video');
    const closeBtn = document.getElementById('modal-close-btn');
    const howItWorksBtn = document.getElementById('how-it-works-btn');

    // YouTube video URL (placeholder - replace with actual video ID)
    const videoUrl = 'https://www.youtube.com/embed/dQw4w9WgXcQ?autoplay=1&rel=0';

    if (!modal || !videoIframe || !closeBtn || !howItWorksBtn) return;

    // Open modal
    howItWorksBtn.addEventListener('click', function(e) {
        e.preventDefault();
        videoIframe.src = videoUrl;
        modal.classList.add('active');
        document.body.style.overflow = 'hidden';
    });

    // Close modal function
    function closeModal() {
        modal.classList.remove('active');
        videoIframe.src = '';
        document.body.style.overflow = '';
    }

    // Close on close button click
    closeBtn.addEventListener('click', closeModal);

    // Close on overlay click (clicking outside modal)
    modal.addEventListener('click', function(e) {
        if (e.target === modal) {
            closeModal();
        }
    });

    // Close on Escape key
    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape' && modal.classList.contains('active')) {
            closeModal();
        }
    });
});
