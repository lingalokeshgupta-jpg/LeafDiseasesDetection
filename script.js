/* script.js */
function detectDisease() {

    const input = document.getElementById('leafImageInput');
    const resultDiv = document.getElementById('result');
    
    if (input.files && input.files[0]) {
        const formData = new FormData();
        formData.append('file', input.files[0]);

        fetch('/detect', {
            method: 'POST',
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            resultDiv.innerHTML = `<p>Disease Detection Result: ${data.result} (Confidence: ${data.confidence}%)</p>`;
        })
        .catch(error => {
            console.error('Error:', error);
            resultDiv.innerHTML = '<p>Error detecting disease. Please try again.</p>';
        });
    } else {
        alert('Please upload an image');
    }
}
