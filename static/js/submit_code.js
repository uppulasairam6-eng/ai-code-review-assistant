    const form = document.getElementById('codeForm');
    const button = document.getElementById('reviewButton');
    const status = document.getElementById('reviewStatus');
    const result = document.getElementById('reviewResult');
    form.addEventListener('submit', async function(event) {
        event.preventDefault();
        button.disabled = true;
        button.textContent = 'Reviewing...';
        status.textContent = 'Gemini is reviewing your code...';
        result.textContent = '';
        try {
            const response = await fetch(window.location.href, {
                method: 'POST',
                body: new FormData(form)
            });
            if (!response.ok) {
                throw new Error('Failed to generate review.');
            }
            const reader = response.body.getReader();
            const decoder = new TextDecoder();
            while (true) {
                const { done, value } = await reader.read();
                if (done) {
                    break;
                }
                result.textContent += decoder.decode(value, {
                    stream: true
                });
            }
            result.textContent += decoder.decode();
            status.textContent = 'Review completed!';
        } catch (error) {
            status.textContent = error.message;
        } finally {
            button.disabled = false;
            button.textContent = 'Review Code';
        }
    });