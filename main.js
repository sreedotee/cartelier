/* Cartelier Experiences — restrained interaction layer.
   Soft, slow, considered. No flashy animation per the brand primer. */

(function () {
  'use strict';

  /* ---- Nav: transparent over hero, solidifies on scroll ---- */
  const nav = document.getElementById('nav');
  const onScroll = () => nav.classList.toggle('scrolled', window.scrollY > 80);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  /* ---- Mobile drawer ---- */
  const toggle = document.getElementById('navToggle');
  const drawer = document.getElementById('drawer');
  const setDrawer = (open) => {
    toggle.classList.toggle('open', open);
    drawer.classList.toggle('open', open);
    toggle.setAttribute('aria-expanded', String(open));
    drawer.setAttribute('aria-hidden', String(!open));
    document.body.style.overflow = open ? 'hidden' : '';
  };
  toggle.addEventListener('click', () => setDrawer(!drawer.classList.contains('open')));
  drawer.querySelectorAll('a').forEach((a) => a.addEventListener('click', () => setDrawer(false)));

  /* ---- Reveal on scroll ---- */
  const io = new IntersectionObserver(
    (entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) {
          e.target.classList.add('in');
          io.unobserve(e.target);
        }
      });
    },
    { threshold: 0.16, rootMargin: '0px 0px -8% 0px' }
  );
  document.querySelectorAll('.reveal').forEach((el) => io.observe(el));

  /* ---- Quiet count-up for the Cartelier Standard ---- */
  const fmt = (n) => n.toLocaleString('en-US');
  const countUp = (el) => {
    const target = parseInt(el.dataset.count, 10);
    const suffix = el.dataset.suffix || '';
    const dur = 1400;
    const start = performance.now();
    const tick = (now) => {
      const p = Math.min((now - start) / dur, 1);
      const eased = 1 - Math.pow(1 - p, 3);
      el.textContent = fmt(Math.round(target * eased)) + (p === 1 ? suffix : '');
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  };
  const statIO = new IntersectionObserver(
    (entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting && e.target.dataset.count) {
          countUp(e.target);
          statIO.unobserve(e.target);
        }
      });
    },
    { threshold: 0.6 }
  );
  document.querySelectorAll('.stat__num[data-count]').forEach((el) => statIO.observe(el));

  /* ---- Inquiry forms (front-end only; wire to CRM/endpoint at build) ---- */
  document.querySelectorAll('#intentForm, form.js-inquiry').forEach((form) => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const name = form.querySelector('#name');
      const email = form.querySelector('#email');
      if ((name && !name.value.trim()) || (email && !email.value.trim())) {
        (name && !name.value.trim() ? name : email).focus();
        return;
      }
      form.querySelectorAll('input, textarea, select, button').forEach((f) => (f.disabled = true));
      const done = form.querySelector('.form__done');
      if (done) done.hidden = false;
    });
  });

  const news = document.getElementById('newsForm');
  if (news) news.addEventListener('submit', (e) => {
    e.preventDefault();
    news.querySelector('input').value = '';
    news.querySelector('input').placeholder = 'Thank you';
  });

  /* ---- Year ---- */
  const y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();
