document.addEventListener('DOMContentLoaded', () => {
    const particleLayer = document.querySelector('.particle-layer');
    if (particleLayer) {
        const particles = 120;
        for (let i = 0; i < particles; i += 1) {
            const dot = document.createElement('span');
            const size = Math.random() * 2 + 1;
            dot.style.position = 'absolute';
            dot.style.width = `${size}px`;
            dot.style.height = `${size}px`;
            dot.style.borderRadius = '50%';
            dot.style.background = Math.random() > 0.6 ? 'rgba(255,0,255,0.6)' : 'rgba(0,255,255,0.65)';
            dot.style.top = `${Math.random() * 100}%`;
            dot.style.left = `${Math.random() * 100}%`;
            const duration = 12 + Math.random() * 18;
            dot.style.animation = `floatParticle ${duration}s ease-in-out ${Math.random() * duration}s infinite`;
            particleLayer.appendChild(dot);
        }
    }

    const style = document.createElement('style');
    style.innerHTML = `
        @keyframes floatParticle {
            0%, 100% {
                transform: translate3d(0, 0, 0);
                opacity: 0.35;
            }
            50% {
                transform: translate3d(${(Math.random() - 0.5) * 40}px, ${(Math.random() - 0.5) * 60}px, 0);
                opacity: 0.8;
            }
        }
    `;
    document.head.appendChild(style);

    const observer = new IntersectionObserver(entries => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
            }
        });
    }, { threshold: 0.15, rootMargin: '0px 0px -10% 0px' });

    document.querySelectorAll('.reveal').forEach(el => observer.observe(el));

    const hero = document.querySelector('.hero');
    if (hero) {
        const lines = 60;
        for (let i = 0; i < lines; i += 1) {
            const beam = document.createElement('span');
            beam.className = 'hero-beam';
            beam.style.position = 'absolute';
            beam.style.width = '1px';
            beam.style.height = `${120 + Math.random() * 240}px`;
            beam.style.background = 'linear-gradient(180deg, rgba(0,255,255,0.6), transparent)';
            beam.style.left = `${Math.random() * 100}%`;
            beam.style.top = `${Math.random() * 100}%`;
            beam.style.opacity = 0.12 + Math.random() * 0.12;
            beam.style.filter = 'blur(0.5px)';
            beam.style.animation = `beamFloat ${14 + Math.random() * 10}s ease-in-out ${Math.random() * 6}s infinite`;
            hero.appendChild(beam);
        }

        const beamStyle = document.createElement('style');
        beamStyle.innerHTML += `
            @keyframes beamFloat {
                0%, 100% { transform: translateY(-6px); opacity: 0.08; }
                50% { transform: translateY(6px); opacity: 0.22; }
            }
        `;
        document.head.appendChild(beamStyle);
    }
});
