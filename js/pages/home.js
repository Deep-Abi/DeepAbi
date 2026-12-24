/**
 * Home page JS: minimal particle field in the hero background,
 * mouse parallax on the hero illustration, a subtle 3D tilt effect on the
 * service preview cards, an
 * auto-advancing testimonial carousel with hover-to-pause, .
 */
document.addEventListener('DOMContentLoaded', () => {
  initParticles();
  initParallax();
  initTestimonialCarousel();
});

function initParticles() {
  const canvas = document.getElementById('particles');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function resize() {
    canvas.width = canvas.offsetWidth;
    canvas.height = canvas.offsetHeight;
  }
  resize();
  window.addEventListener('resize', resize);

  const COUNT = 46;
  const particles = Array.from({ length: COUNT }, () => ({
    x: Math.random() * canvas.width,
    y: Math.random() * canvas.height,
    r: Math.random() * 1.6 + 0.6,
    vx: (Math.random() - 0.5) * 0.15,
    vy: (Math.random() - 0.5) * 0.15,
  }));

  function draw() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = 'rgba(20, 184, 255, 0.55)';
    particles.forEach(p => {
      p.x += p.vx;
      p.y += p.vy;
      if (p.x < 0 || p.x > canvas.width) p.vx *= -1;
      if (p.y < 0 || p.y > canvas.height) p.vy *= -1;
      ctx.beginPath();
      ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
      ctx.fill();
    });
    if (!reduceMotion) requestAnimationFrame(draw);
  }
  draw();
}

/* ---------- Mouse parallax on the hero illustration ---------- */
function initParallax() {
  const hero = document.getElementById('hero');
  const visual = document.getElementById('heroParallax');
  if (!hero || !visual) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  if (window.matchMedia('(max-width: 768px)').matches) return; // skip on touch/small screens

  hero.addEventListener('mousemove', (e) => {
    const rect = hero.getBoundingClientRect();
    const relX = (e.clientX - rect.left) / rect.width - 0.5;
    const relY = (e.clientY - rect.top) / rect.height - 0.5;
    visual.style.transform = `translate(${relX * -18}px, ${relY * -14}px)`;
  });

  hero.addEventListener('mouseleave', () => {
    visual.style.transform = '';
  });
}

/* ---------- Testimonial carousel: auto-advance + dots + arrows + hover-to-pause ---------- */
function initTestimonialCarousel() {
  const track = document.getElementById('testimonialTrack');
  const dotsWrap = document.getElementById('testimonialDots');
  const carousel = document.getElementById('testimonialCarousel');
  const prevBtn = document.getElementById('testimonialPrev');
  const nextBtn = document.getElementById('testimonialNext');
  if (!track || !dotsWrap || !carousel) return;

  const slides = Array.from(track.querySelectorAll('.testimonial-slide'));
  if (!slides.length) return;

  let current = 0;
  let timer = null;
  const INTERVAL = 4500;
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  slides.forEach((slide, i) => {
    const dot = document.createElement('button');
    dot.type = 'button';
    dot.setAttribute('role', 'tab');
    dot.setAttribute('aria-label', `Show testimonial ${i + 1} of ${slides.length}`);
    dot.addEventListener('click', () => { goTo(i); start(); });
    dotsWrap.appendChild(dot);
  });
  const dots = Array.from(dotsWrap.children);

  function render() {
    slides.forEach((s, i) => s.classList.toggle('active', i === current));
    dots.forEach((d, i) => d.classList.toggle('active', i === current));
  }

  function goTo(index) {
    current = (index + slides.length) % slides.length; // wraps both directions — infinite loop
    render();
  }

  function next() { goTo(current + 1); }
  function prev() { goTo(current - 1); }

  function start() {
    if (reduceMotion || slides.length < 2) return;
    stop();
    timer = setInterval(next, INTERVAL);
  }
  function stop() {
    if (timer) clearInterval(timer);
    timer = null;
  }

  render();
  start();

  if (nextBtn) nextBtn.addEventListener('click', () => { next(); start(); });
  if (prevBtn) prevBtn.addEventListener('click', () => { prev(); start(); });

  carousel.addEventListener('mouseenter', stop);
  carousel.addEventListener('mouseleave', start);
  carousel.addEventListener('focusin', stop);
  carousel.addEventListener('focusout', start);
}

/* The device card-stack cycle that lived here was removed with the showcase:
   the block now lives on service-website-development.html as a CSS-only loop
   (.device-loop in css/pages/services.css) and needs no JavaScript. */

/* ---------- Hero supporting line: looping type / hold / delete ----------
   Accessibility and no-JS:
     The complete phrase ships in .tag-text. With JavaScript off, or under
     reduced motion, it is simply left alone. When the loop runs, .tag-text is
     marked aria-hidden and a single visually hidden copy carries the text, so
     the phrase is announced once and never re-announced on each cycle.

   Layout stability:
     The untyped remainder stays in the layout at visibility:hidden, so the
     line keeps its full width and height at every frame and nothing below it
     — description, buttons, artwork, benefit cards — can move. The cursor is
     a zero-width element drawn with a box-shadow, so it costs no layout
     either.

   The loop pauses when the hero scrolls out of view or the tab is hidden, and
   a keyboard-reachable button toggles it. */
document.addEventListener('DOMContentLoaded', () => {
  const line = document.getElementById('heroTagline');
  if (!line) return;
  const text = line.querySelector('.tag-text');
  if (!text) return;

  const full = text.textContent;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  const sr = document.createElement('span');
  sr.className = 'sr-only';
  sr.textContent = full;
  line.appendChild(sr);

  text.setAttribute('aria-hidden', 'true');
  const typed = document.createElement('span');
  const caret = document.createElement('span');
  const rest = document.createElement('span');
  caret.className = 'tag-caret';
  rest.className = 'tag-rest';
  rest.textContent = full;
  text.textContent = '';
  text.append(typed, caret, rest);

  const toggle = document.createElement('button');
  toggle.type = 'button';
  toggle.className = 'tag-toggle';
  toggle.setAttribute('aria-controls', 'heroTagline');
  line.appendChild(toggle);

  const TYPE = 80, DELETE = 42, HOLD = 3000, BEFORE = 900;
  let i = 0, mode = 'typing', timer = null;
  let onScreen = true, userPaused = false;

  function render() {
    typed.textContent = full.slice(0, i);
    rest.textContent = full.slice(i);
  }

  function step() {
    if (mode === 'typing') {
      i += 1; render();
      if (i >= full.length) { mode = 'holding'; return schedule(HOLD); }
      return schedule(TYPE);
    }
    if (mode === 'holding') { mode = 'deleting'; return schedule(DELETE); }
    if (mode === 'deleting') {
      i -= 1; render();
      if (i <= 0) { mode = 'typing'; return schedule(BEFORE); }
      return schedule(DELETE);
    }
  }

  function schedule(ms) {
    clearTimeout(timer);
    if (userPaused || !onScreen || document.hidden) { timer = null; return; }
    timer = setTimeout(step, ms);
  }

  function play() {
    if (timer || userPaused || !onScreen || document.hidden) return;
    schedule(TYPE);
  }
  function halt() { clearTimeout(timer); timer = null; }

  function setToggle() {
    toggle.textContent = userPaused ? 'Play' : 'Pause';
    toggle.setAttribute('aria-label',
      userPaused ? 'Resume the animated hero text' : 'Pause the animated hero text');
    toggle.setAttribute('aria-pressed', String(userPaused));
  }
  toggle.addEventListener('click', () => {
    userPaused = !userPaused;
    setToggle();
    if (userPaused) { halt(); i = full.length; render(); } else { play(); }
  });
  setToggle();

  document.addEventListener('visibilitychange', () => {
    if (document.hidden) halt(); else play();
  });

  if ('IntersectionObserver' in window) {
    new IntersectionObserver((entries) => {
      entries.forEach((e) => { onScreen = e.isIntersecting; onScreen ? play() : halt(); });
    }, { threshold: 0.2 }).observe(line);
  }

  render();
  schedule(BEFORE);
});
