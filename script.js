// Portfolio Website - JavaScript
document.addEventListener('DOMContentLoaded', function() {
    
    // ========== LOADING ANIMATION ==========
    const pageLoader = document.querySelector('.page-loader');
    window.addEventListener('load', function() {
        setTimeout(() => {
            pageLoader.style.opacity = '0';
            setTimeout(() => {
                pageLoader.style.display = 'none';
            }, 500);
        }, 1000);
    });
    
    // ========== MOBILE MENU TOGGLE ==========
    const menuToggle = document.querySelector('.menu-toggle');
    const navLinks = document.querySelector('.nav-links');
    const navItems = document.querySelectorAll('.nav-link');
    
    menuToggle.addEventListener('click', function() {
        this.classList.toggle('active');
        navLinks.classList.toggle('active');
        document.body.style.overflow = navLinks.classList.contains('active') ? 'hidden' : '';
    });
    
    // Menyu itemlərinə klikləndikdə menyunu bağla
    navItems.forEach(item => {
        item.addEventListener('click', () => {
            menuToggle.classList.remove('active');
            navLinks.classList.remove('active');
            document.body.style.overflow = '';
        });
    });
    
    // ========== NAVBAR SCROLL EFFECT ==========
    const navbar = document.querySelector('.navbar');
    window.addEventListener('scroll', function() {
        if (window.scrollY > 50) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    });
    
    // ========== SMOOTH SCROLL ==========
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            
            const targetId = this.getAttribute('href');
            if (targetId === '#') return;
            
            const targetElement = document.querySelector(targetId);
            if (targetElement) {
                // Menyu bağlamaq (mobil üçün)
                menuToggle.classList.remove('active');
                navLinks.classList.remove('active');
                document.body.style.overflow = '';
                
                // Scroll animasiyası
                const navbarHeight = navbar.offsetHeight;
                const targetPosition = targetElement.offsetTop - navbarHeight;
                
                window.scrollTo({
                    top: targetPosition,
                    behavior: 'smooth'
                });
            }
        });
    });
    
    // ========== ACTIVE NAV LINK ON SCROLL ==========
    const sections = document.querySelectorAll('section');
    
    function highlightNavLink() {
        let current = '';
        const navbarHeight = navbar.offsetHeight;
        
        sections.forEach(section => {
            const sectionTop = section.offsetTop;
            const sectionHeight = section.clientHeight;
            
            if (window.scrollY >= (sectionTop - navbarHeight - 100)) {
                current = section.getAttribute('id');
            }
        });
        
        navItems.forEach(item => {
            item.classList.remove('active');
            if (item.getAttribute('href') === `#${current}`) {
                item.classList.add('active');
            }
        });
    }
    
    window.addEventListener('scroll', highlightNavLink);
    highlightNavLink(); // İlk yüklənmədə
    
// ========== TYPING EFFECT ==========
const typingText = document.querySelector('.typing-text');
const titles = [
    "Layihə Rəhbəri",
    "Qrant Müsabiqəsi Qalibi",
    "UI/UX Dizayner",
    "Sosial Media Meneceri",
    "Gənc Lider",
    "Startup Founder",
    "İnnovasiya Mütəxəssisi",
    "Texnologiya Təşəbbüskarı"
];

let titleIndex = 0;
let charIndex = 0;
let isDeleting = false;
let isPaused = false;

function typeEffect() {
    if (isPaused) return;
    
    const currentTitle = titles[titleIndex];
    
    if (!isDeleting) {
        // Yazma
        typingText.textContent = currentTitle.substring(0, charIndex + 1);
        charIndex++;
        
        if (charIndex === currentTitle.length) {
            isPaused = true;
            // 2 saniyə gözlə
            setTimeout(() => {
                isPaused = false;
                isDeleting = true;
            }, 2000);
        }
    } else {
        // Silmə
        typingText.textContent = currentTitle.substring(0, charIndex - 1);
        charIndex--;
        
        if (charIndex === 0) {
            isDeleting = false;
            titleIndex = (titleIndex + 1) % titles.length;
        }
    }
    
    const typingSpeed = isDeleting ? 50 : 100;
    setTimeout(typeEffect, typingSpeed);
}

// 1 saniyə gözlədikdən sonra başlat
setTimeout(typeEffect, 1000);

    // ========== STATS COUNTER ==========
    const stats = document.querySelectorAll('.stat-number');
    let counted = false;
    
    function countStats() {
        const statsSection = document.querySelector('.hero-stats');
        const statsPosition = statsSection.getBoundingClientRect().top;
        const screenPosition = window.innerHeight / 1.3;
        
        if (statsPosition < screenPosition && !counted) {
            stats.forEach(stat => {
                const target = parseInt(stat.getAttribute('data-count'));
                const duration = 2000; // 2 saniyə
                const increment = target / (duration / 16);
                let current = 0;
                
                const timer = setInterval(() => {
                    current += increment;
                    if (current >= target) {
                        current = target;
                        clearInterval(timer);
                    }
                    stat.textContent = Math.floor(current);
                }, 16);
            });
            
            counted = true;
        }
    }
    
    window.addEventListener('scroll', countStats);
    
    // ========== SCROLL REVEAL ANIMATION ==========
    const revealElements = document.querySelectorAll('.about-card, .project-card, .timeline-item, .achievement-card');
    
    function revealOnScroll() {
        revealElements.forEach(element => {
            const elementTop = element.getBoundingClientRect().top;
            const windowHeight = window.innerHeight;
            
            if (elementTop < windowHeight - 100) {
                element.classList.add('active');
            }
        });
    }
    
    revealElements.forEach(el => {
        el.classList.add('reveal');
    });
    
    window.addEventListener('scroll', revealOnScroll);
    revealOnScroll(); // İlkin yoxlama
    
    // ========== FORM SUBMISSION ==========
    const contactForm = document.getElementById('contactForm');
    const submitBtn = contactForm ? contactForm.querySelector('.btn-submit') : null;
    
    if (contactForm && submitBtn) {
        contactForm.addEventListener('submit', function(e) {
            e.preventDefault();
            
            const originalText = submitBtn.querySelector('span').textContent;
            
            // Simulyasiya edilmiş göndərmə
            submitBtn.querySelector('span').textContent = 'Göndərilir...';
            submitBtn.disabled = true;
            
            setTimeout(() => {
                // Uğurlu mesaj
                const successMsg = document.createElement('div');
                successMsg.className = 'success-message show';
                successMsg.innerHTML = `
                    <i class="fas fa-check-circle"></i>
                    <span>Mesajınız uğurla göndərildi! Tezliklə sizinlə əlaqə saxlayacağam.</span>
                `;
                
                contactForm.parentNode.insertBefore(successMsg, contactForm);
                contactForm.reset();
                
                // Düyməni geri qaytar
                submitBtn.querySelector('span').textContent = originalText;
                submitBtn.disabled = false;
                
                // 5 saniyədən sonra mesajı sil
                setTimeout(() => {
                    successMsg.remove();
                }, 5000);
            }, 2000);
        });
    }
    
    // ========== CV DOWNLOAD ==========
    const downloadCvBtn = document.querySelector('.download-cv');
    if (downloadCvBtn) {
        downloadCvBtn.addEventListener('click', function(e) {
            e.preventDefault();
            
            // Burada CV-ni yükləmə məntiqi olacaq
            alert('CV yüklənməsi hazırlanır...\n\nQısa müddətdə bu funksiya aktiv olacaq.');
            
            // Simulyasiya
            /*
            const link = document.createElement('a');
            link.href = 'assets/cv/Senan-Mirzeyev-CV.pdf';
            link.download = 'Senan-Mirzeyev-CV.pdf';
            document.body.appendChild(link);
            link.click();
            document.body.removeChild(link);
            */
        });
    }
    
    // ========== IMAGE LAZY LOADING ==========
    const images = document.querySelectorAll('img');
    const imageOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px 50px 0px'
    };
    
    const imageObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.src = img.dataset.src;
                img.classList.add('loaded');
                observer.unobserve(img);
            }
        });
    }, imageOptions);
    
    images.forEach(img => {
        if (img.dataset.src) {
            imageObserver.observe(img);
        }
    });
    
    // ========== FLOATING SHAPES ANIMATION ==========
    const shapes = document.querySelectorAll('.shape');
    
    function animateShapes() {
        shapes.forEach((shape, index) => {
            const speed = 0.0005 + (index * 0.0002);
            const x = Math.sin(Date.now() * speed) * 20;
            const y = Math.cos(Date.now() * speed) * 20;
            
            shape.style.transform = `translate(${x}px, ${y}px) rotate(${x}deg)`;
        });
        
        requestAnimationFrame(animateShapes);
    }
    
    if (shapes.length > 0) {
        animateShapes();
    }
    
    // ========== PROJECT CARD HOVER EFFECTS ==========
    const projectCards = document.querySelectorAll('.project-card');
    
    projectCards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            const image = this.querySelector('.project-thumb');
            if (image) {
                image.style.transform = 'scale(1.05)';
            }
        });
        
        card.addEventListener('mouseleave', function() {
            const image = this.querySelector('.project-thumb');
            if (image) {
                image.style.transform = 'scale(1)';
            }
        });
    });
    
    // ========== SKILL TAGS HOVER EFFECT ==========
    const skillTags = document.querySelectorAll('.skill-tag');
    
    skillTags.forEach(tag => {
        tag.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-3px) scale(1.05)';
        });
        
        tag.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0) scale(1)';
        });
    });
    
    // ========== THEME TOGGLE (Optional Feature) ==========
    // Əlavə etmək istəsəniz:
    /*
    const themeToggle = document.createElement('button');
    themeToggle.className = 'theme-toggle';
    themeToggle.innerHTML = '<i class="fas fa-moon"></i>';
    document.querySelector('.navbar .container').appendChild(themeToggle);
    
    themeToggle.addEventListener('click', function() {
        document.body.classList.toggle('light-theme');
        
        if (document.body.classList.contains('light-theme')) {
            this.innerHTML = '<i class="fas fa-sun"></i>';
            localStorage.setItem('theme', 'light');
        } else {
            this.innerHTML = '<i class="fas fa-moon"></i>';
            localStorage.setItem('theme', 'dark');
        }
    });
    
    // Saxlanmış tema
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme === 'light') {
        document.body.classList.add('light-theme');
        themeToggle.innerHTML = '<i class="fas fa-sun"></i>';
    }
    */
    
    // ========== PARTICLE BACKGROUND ==========
    if (typeof particlesJS !== 'undefined') {
        particlesJS('particles-js', {
            particles: {
                number: { value: 80, density: { enable: true, value_area: 800 } },
                color: { value: "#6366f1" },
                shape: { type: "circle" },
                opacity: { value: 0.3, random: true },
                size: { value: 3, random: true },
                line_linked: {
                    enable: true,
                    distance: 150,
                    color: "#6366f1",
                    opacity: 0.2,
                    width: 1
                },
                move: {
                    enable: true,
                    speed: 2,
                    direction: "none",
                    random: true,
                    straight: false,
                    out_mode: "out",
                    bounce: false
                }
            },
            interactivity: {
                detect_on: "canvas",
                events: {
                    onhover: { enable: true, mode: "repulse" },
                    onclick: { enable: true, mode: "push" }
                }
            }
        });
    }
    
    // ========== SCROLL PROGRESS BAR (Optional) ==========
    /*
    const progressBar = document.createElement('div');
    progressBar.className = 'scroll-progress';
    document.body.appendChild(progressBar);
    
    window.addEventListener('scroll', function() {
        const winScroll = document.body.scrollTop || document.documentElement.scrollTop;
        const height = document.documentElement.scrollHeight - document.documentElement.clientHeight;
        const scrolled = (winScroll / height) * 100;
        progressBar.style.width = scrolled + '%';
    });
    */
    
});

// ========== ADDITIONAL FEATURES ==========

// Parallax Effect
window.addEventListener('scroll', function() {
    const scrolled = window.pageYOffset;
    const parallaxElements = document.querySelectorAll('.parallax');
    
    parallaxElements.forEach(element => {
        const speed = element.dataset.speed || 0.5;
        element.style.transform = `translateY(${scrolled * speed}px)`;
    });
});

// Keyboard Shortcuts
document.addEventListener('keydown', function(e) {
    // ESC - Menyunu bağlamaq
    if (e.key === 'Escape') {
        document.querySelector('.nav-links')?.classList.remove('active');
        document.querySelector('.menu-toggle')?.classList.remove('active');
        document.body.style.overflow = '';
    }
    
    // H - Ana səhifəyə qayıtmaq
    if (e.key === 'h' || e.key === 'H') {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    }
    
    // C - Əlaqə bölməsinə keçmək
    if (e.key === 'c' || e.key === 'C') {
        document.querySelector('#contact')?.scrollIntoView({ behavior: 'smooth' });
    }
});