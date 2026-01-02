const cards = document.querySelectorAll('.reveal');

window.addEventListener('scroll', () => {
    cards.forEach(card => {
        const posisi = card.getBoundingClientRect().top;
        if (posisi < window.innerHeight - 120) {
            card.classList.add('active');
        }
    });
});
