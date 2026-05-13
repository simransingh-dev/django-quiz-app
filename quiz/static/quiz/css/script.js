let timeLeft = 60;

const timer = document.getElementById('time');

const countdown = setInterval(() => {

    timeLeft--;
    timer.innerText = timeLeft;

    if (timeLeft <= 0) {
        clearInterval(countdown);
        alert('Time is up! Quiz will submit automatically.');
        document.querySelector('form').submit();
    }

}, 1000);