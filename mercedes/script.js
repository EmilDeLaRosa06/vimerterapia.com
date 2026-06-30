const navToggle = document.querySelector('.nav-toggle');
const navLinks = document.querySelector('.nav-links');
const scrollTopButton = document.querySelector('.scroll-top');
const accordions = document.querySelectorAll('.accordion');

if (navToggle && navLinks) {
  navToggle.addEventListener('click', () => {
    const expanded = navToggle.getAttribute('aria-expanded') === 'true';
    navToggle.setAttribute('aria-expanded', String(!expanded));
    navLinks.classList.toggle('open');
  });
}

if (scrollTopButton) {
  window.addEventListener('scroll', () => {
    if (window.scrollY > 400) {
      scrollTopButton.classList.add('show');
    } else {
      scrollTopButton.classList.remove('show');
    }
  });

  scrollTopButton.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
}

accordions.forEach((accordion) => {
  accordion.addEventListener('click', () => {
    const expanded = accordion.getAttribute('aria-expanded') === 'true';
    accordion.setAttribute('aria-expanded', String(!expanded));
    const panel = accordion.nextElementSibling;
    if (!expanded) {
      panel.style.maxHeight = `${panel.scrollHeight}px`;
    } else {
      panel.style.maxHeight = '0';
    }
  });
});

const linkElements = document.querySelectorAll('a[href^="#"]');
linkElements.forEach((link) => {
  link.addEventListener('click', (event) => {
    if (link.hash.length > 0) {
      const target = document.querySelector(link.hash);
      if (target) {
        event.preventDefault();
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        if (navLinks && navLinks.classList.contains('open')) {
          navLinks.classList.remove('open');
          navToggle.setAttribute('aria-expanded', 'false');
        }
      }
    }
  });
});

const revealItems = document.querySelectorAll('.section-heading, .service-card, .therapist-card, .testimonial-card, .benefit-card, .glass-card, .contact-details, .contact-form-wrapper, .gallery-grid img');
const observer = new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (entry.isIntersecting) {
      entry.target.classList.add('visible');
      observer.unobserve(entry.target);
    }
  });
}, { threshold: 0.15 });

revealItems.forEach((item) => {
  item.classList.add('reveal');
  observer.observe(item);
});

const counters = document.querySelectorAll('[data-count]');
const counterObserver = new IntersectionObserver((entries, obs) => {
  entries.forEach((entry) => {
    if (!entry.isIntersecting) return;
    const element = entry.target;
    const target = Number(element.getAttribute('data-count'));
    const duration = 1400;
    const start = performance.now();
    const step = (time) => {
      const progress = Math.min((time - start) / duration, 1);
      const value = Math.floor(progress * target);
      element.textContent = `${value}`;
      if (progress < 1) {
        requestAnimationFrame(step);
      } else {
        element.textContent = `${target}`;
      }
    };
    requestAnimationFrame(step);
    obs.unobserve(element);
  });
}, { threshold: 0.6 });

counters.forEach((counter) => counterObserver.observe(counter));

const galleryImages = document.querySelectorAll('.gallery-grid img');
if (galleryImages.length) {
  const lightbox = document.createElement('div');
  lightbox.className = 'lightbox';
  lightbox.innerHTML = '<button type="button" aria-label="Cerrar">×</button><img alt="Vista ampliada" />';
  document.body.appendChild(lightbox);

  const lightboxImage = lightbox.querySelector('img');
  const closeButton = lightbox.querySelector('button');

  const openLightbox = (src, alt) => {
    lightboxImage.src = src;
    lightboxImage.alt = alt;
    lightbox.classList.add('open');
    document.body.style.overflow = 'hidden';
  };

  const closeLightbox = () => {
    lightbox.classList.remove('open');
    document.body.style.overflow = '';
  };

  galleryImages.forEach((image) => {
    image.addEventListener('click', () => openLightbox(image.src, image.alt));
  });

  closeButton.addEventListener('click', closeLightbox);
  lightbox.addEventListener('click', (event) => {
    if (event.target === lightbox) {
      closeLightbox();
    }
  });
}

const testimonials = document.querySelector('.testimonial-carousel');
if (testimonials) {
  const track = testimonials.querySelector('.testimonial-track');
  const cards = Array.from(track.children);
  const prevBtn = testimonials.querySelector('[data-direction="prev"]');
  const nextBtn = testimonials.querySelector('[data-direction="next"]');
  let currentIndex = 0;

  const updateCarousel = () => {
    track.style.transform = `translateX(-${currentIndex * 100}%)`;
  };

  prevBtn?.addEventListener('click', () => {
    currentIndex = (currentIndex - 1 + cards.length) % cards.length;
    updateCarousel();
  });

  nextBtn?.addEventListener('click', () => {
    currentIndex = (currentIndex + 1) % cards.length;
    updateCarousel();
  });

  setInterval(() => {
    currentIndex = (currentIndex + 1) % cards.length;
    updateCarousel();
  }, 6000);
}
