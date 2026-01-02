document.addEventListener('DOMContentLoaded', () => {
    const slider = document.getElementById('slider');
    const dots = document.querySelectorAll('.dot');
    const totalSlides = dots.length;
    let index = 0;

    function updateSlider() {
        // Geser slider berdasarkan index (0, 100, 200, dst)
        slider.style.transform = `translateX(-${index * 100}vw)`;
        
        // Update tampilan dots
        dots.forEach(dot => dot.classList.remove('active'));
        dots[index].classList.add('active');
    }

    function autoSlide() {
        index++;
        if (index >= totalSlides) {
            index = 0;
        }
        updateSlider();
    }

    // Jalankan otomatis setiap 4 detik
    let slideTimer = setInterval(autoSlide, 4000);

    // Navigasi manual lewat klik titik (dots)
    dots.forEach((dot, i) => {
        dot.addEventListener('click', () => {
            index = i;
            updateSlider();
            
            // Reset timer agar tidak langsung pindah setelah diklik manual
            clearInterval(slideTimer);
            slideTimer = setInterval(autoSlide, 4000);
        });
    });
});