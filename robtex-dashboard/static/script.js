const socket = io();

const temp = document.getElementById('temp');
const hum = document.getElementById('hum');
const gas = document.getElementById('gas');

socket.on('data', (data) => {
    const parts = data.split(',');
    if(parts.length === 3){
        temp.textContent = parts[0] + ' °C';
        hum.textContent = parts[1] + ' %';
        gas.textContent = parts[2];
    }
});
