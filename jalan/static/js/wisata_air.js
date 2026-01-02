const cards = document.querySelectorAll('.reveal');

const revealOnScroll = () => {
    cards.forEach(card => {
        const top = card.getBoundingClientRect().top;
        const windowHeight = window.innerHeight;

        if (top < windowHeight - 100) {
            card.classList.add('active');
        }
    });
};

window.addEventListener('scroll', revealOnScroll);
revealOnScroll();
