document.getElementById('api-btn').addEventListener('click', function() {
    fetch('/api/test/')
        .then(response => response.json())
        .then(data => {
            document.getElementById('api-result').innerText = JSON.stringify(data);
        })
        .catch(error => {
            document.getElementById('api-result').innerText = 'Error: ' + error;
        });
});
