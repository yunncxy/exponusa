const cards = document.querySelectorAll('.card');

window.addEventListener('scroll', () => {
    cards.forEach(card => {
        const pos = card.getBoundingClientRect().top;
        const screen = window.innerHeight;

        if (pos < screen - 100) {
            card.classList.add('active');
        }
    });
});
