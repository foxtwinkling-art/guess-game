const input = document.getElementById('input');
const sendbtn = document.getElementById('sendbtn');
const message = document.getElementById('message');

async function guess() {
    const number = input.value;
    const response = await fetch('/guess', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({"number": number})
    });
    const data = await response.json();
    message.textContent = data.result;
    input.value = '';
}

sendbtn.addEventListener('click', guess);

input.addEventListener('keypress', (event) => {
    if (event.key === 'Enter') {
        guess();
    }
})