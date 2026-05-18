/* Crafted Celebration — shared site script */
(function () {
  'use strict';

  // Reveal on scroll
  const io = new IntersectionObserver((entries) => {
    entries.forEach(e => {
      if (e.isIntersecting) {
        e.target.classList.add('in');
        io.unobserve(e.target);
      }
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -60px 0px' });

  document.querySelectorAll('.reveal').forEach(el => io.observe(el));

  // Mobile drawer
  const hamburger = document.querySelector('.hamburger');
  const drawer = document.querySelector('.mobile-drawer');
  if (hamburger && drawer) {
    hamburger.addEventListener('click', () => {
      hamburger.classList.add('open');
      drawer.removeAttribute('hidden');
      drawer.classList.add('open');
      document.body.style.overflow = 'hidden';
    });
    const close = drawer.querySelector('.close');
    if (close) close.addEventListener('click', () => {
      hamburger.classList.remove('open');
      drawer.classList.remove('open');
      setTimeout(() => drawer.setAttribute('hidden', ''), 500);
      document.body.style.overflow = '';
    });
    drawer.querySelectorAll('a').forEach(a => {
      a.addEventListener('click', () => {
        hamburger.classList.remove('open');
        drawer.classList.remove('open');
        document.body.style.overflow = '';
      });
    });
  }

  // FAQ accordion
  document.querySelectorAll('.faq-item').forEach(item => {
    const q = item.querySelector('.faq-q');
    if (!q) return;
    q.addEventListener('click', () => {
      const wasOpen = item.classList.contains('open');
      item.parentElement.querySelectorAll('.faq-item.open').forEach(i => i.classList.remove('open'));
      if (!wasOpen) item.classList.add('open');
    });
  });

  // Header shadow on scroll
  const header = document.querySelector('header.site-header');
  if (header) {
    const onScroll = () => {
      if (window.scrollY > 30) header.classList.add('scrolled');
      else header.classList.remove('scrolled');
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  // Form (demo handler)
  document.querySelectorAll('form[data-demo]').forEach(f => {
    f.addEventListener('submit', (e) => {
      e.preventDefault();
      const btn = f.querySelector('button[type="submit"]');
      if (btn) {
        const orig = btn.innerHTML;
        btn.innerHTML = 'Sending…';
        btn.disabled = true;
        setTimeout(() => {
          btn.innerHTML = 'Thank you — we will be in touch';
          setTimeout(() => { btn.innerHTML = orig; btn.disabled = false; f.reset(); }, 3000);
        }, 800);
      }
    });
  });

  // Set min checkin date to today
  const today = new Date().toISOString().split('T')[0];
  document.querySelectorAll('input[type="date"]').forEach(d => d.min = today);
})();
