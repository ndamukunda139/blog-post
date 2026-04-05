// Basic example script to demonstrate dynamic behavior
document.addEventListener('DOMContentLoaded', function() {
    console.log('Blog page loaded');
});

// Blog JavaScript - Event Delegation for Comments

document.addEventListener('DOMContentLoaded', function() {
    // Handle reply button clicks with event delegation
    document.addEventListener('click', function(e) {
        if (e.target.classList.contains('reply-btn')) {
            const commentId = e.target.getAttribute('data-comment-id');
            const replyForm = document.querySelector(`#reply-form-${commentId}`);
            
            if (replyForm) {
                replyForm.classList.toggle('show');
                
                // Focus on textarea if showing
                if (replyForm.classList.contains('show')) {
                    const textarea = replyForm.querySelector('textarea');
                    if (textarea) {
                        textarea.focus();
                    }
                }
            }
        }
    });

    // Handle cancel reply
    document.addEventListener('click', function(e) {
        if (e.target.classList.contains('cancel-reply-btn')) {
            const replyForm = e.target.closest('.reply-form');
            if (replyForm) {
                replyForm.classList.remove('show');
            }
        }
    });

    // Search form submission
    const searchForm = document.querySelector('.search-form');
    if (searchForm) {
        searchForm.addEventListener('submit', function(e) {
            const input = this.querySelector('input[name="q"]');
            if (!input.value.trim()) {
                e.preventDefault();
                alert('Please enter a search term');
            }
        });
    }
});

// Function to submit comment form (if needed for AJAX)
function submitCommentForm(formId, postId) {
    const form = document.getElementById(formId);
    if (form) {
        form.submit();
    }
}
