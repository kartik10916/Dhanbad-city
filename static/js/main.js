/* ===========================================================
   Dhanbad — Enhanced Interactions
   Scroll-reveal, parallax, typed text, number counters,
   mobile nav, scroll progress, and back-to-top.
   =========================================================== */
(function () {
  'use strict';

  var prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // -------------------------------------------------------
  // 1. Scroll reveal with stagger
  // -------------------------------------------------------
  var revealItems = document.querySelectorAll('.reveal');

  if (prefersReduced || !('IntersectionObserver' in window)) {
    revealItems.forEach(function (el) { el.classList.add('is-visible'); });
  } else {
    // Assign stagger delays within parent groups
    var groups = {};
    revealItems.forEach(function (el) {
      var parent = el.parentElement;
      if (!groups[parent]) { groups[parent] = { idx: 0, el: parent }; }
      // Only stagger siblings in the same container
      var siblings = parent.querySelectorAll(':scope > .reveal');
      if (siblings.length > 1) {
        var idx = Array.prototype.indexOf.call(siblings, el);
        if (idx > 0 && idx <= 9) {
          el.setAttribute('data-delay', idx);
        }
      }
    });

    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.1, rootMargin: '0px 0px -50px 0px' }
    );
    revealItems.forEach(function (el) { observer.observe(el); });
  }

  // -------------------------------------------------------
  // 2. Scroll progress bar
  // -------------------------------------------------------
  var progressBar = document.querySelector('.scroll-progress');
  if (progressBar) {
    window.addEventListener('scroll', function () {
      var scrollTop = window.scrollY || document.documentElement.scrollTop;
      var docHeight = document.documentElement.scrollHeight - window.innerHeight;
      var progress = docHeight > 0 ? (scrollTop / docHeight) * 100 : 0;
      progressBar.style.width = progress + '%';
    }, { passive: true });
  }

  // -------------------------------------------------------
  // 3. Nav scroll state
  // -------------------------------------------------------
  var nav = document.querySelector('.site-nav');
  if (nav) {
    window.addEventListener('scroll', function () {
      if (window.scrollY > 60) {
        nav.classList.add('is-scrolled');
      } else {
        nav.classList.remove('is-scrolled');
      }
    }, { passive: true });
  }

  // -------------------------------------------------------
  // 4. Back to top
  // -------------------------------------------------------
  var backBtn = document.querySelector('.back-to-top');
  if (backBtn) {
    window.addEventListener('scroll', function () {
      if (window.scrollY > 400) {
        backBtn.classList.add('is-visible');
      } else {
        backBtn.classList.remove('is-visible');
      }
    }, { passive: true });

    backBtn.addEventListener('click', function () {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  // -------------------------------------------------------
  // 5. Mobile nav toggle
  // -------------------------------------------------------
  var navToggle = document.querySelector('.nav-toggle');
  var navMenu = document.querySelector('.site-nav nav');
  var navOverlay = document.querySelector('.nav-overlay');

  function closeNav() {
    if (navToggle) navToggle.classList.remove('is-open');
    if (navMenu) navMenu.classList.remove('is-open');
    if (navOverlay) navOverlay.classList.remove('is-visible');
    document.body.style.overflow = '';
  }

  if (navToggle && navMenu) {
    navToggle.addEventListener('click', function () {
      var isOpen = navToggle.classList.toggle('is-open');
      navMenu.classList.toggle('is-open');
      if (navOverlay) navOverlay.classList.toggle('is-visible');
      document.body.style.overflow = isOpen ? 'hidden' : '';
    });
  }
  if (navOverlay) {
    navOverlay.addEventListener('click', closeNav);
  }
  // Close nav on link click (mobile)
  if (navMenu) {
    navMenu.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', closeNav);
    });
  }

  // -------------------------------------------------------
  // 6. Parallax hero glow on mouse move
  // -------------------------------------------------------
  if (!prefersReduced) {
    var heroGlow = document.querySelector('.hero-glow');
    var hero = document.querySelector('.hero');
    if (heroGlow && hero) {
      hero.addEventListener('mousemove', function (e) {
        var rect = hero.getBoundingClientRect();
        var x = (e.clientX - rect.left) / rect.width - 0.5; // -0.5 to 0.5
        var y = (e.clientY - rect.top) / rect.height - 0.5;
        heroGlow.style.transform = 'translate(' + (x * 30) + 'px, ' + (y * 20) + 'px) scale(1)';
      });
      hero.addEventListener('mouseleave', function () {
        heroGlow.style.transform = '';
      });
    }
  }

  // -------------------------------------------------------
  // 7. Animated number counters in fact strip
  // -------------------------------------------------------
  function animateCounter(el) {
    var text = el.textContent.trim();
    // Try to extract a number (e.g., "1894", "19.4 bn tonnes", "1916")
    var match = text.match(/([\d.]+)/);
    if (!match) return;

    var target = parseFloat(match[1]);
    var isFloat = match[1].indexOf('.') !== -1;
    var prefix = text.substring(0, text.indexOf(match[1]));
    var suffix = text.substring(text.indexOf(match[1]) + match[1].length);
    var duration = 1600; // ms
    var start = null;
    var startVal = 0;

    // For large years, start closer to the target
    if (target > 1000) { startVal = target - 100; }

    function step(timestamp) {
      if (!start) start = timestamp;
      var progress = Math.min((timestamp - start) / duration, 1);
      // Ease out cubic
      var eased = 1 - Math.pow(1 - progress, 3);
      var current = startVal + (target - startVal) * eased;
      if (isFloat) {
        el.textContent = prefix + current.toFixed(1) + suffix;
      } else {
        el.textContent = prefix + Math.round(current) + suffix;
      }
      if (progress < 1) {
        requestAnimationFrame(step);
      } else {
        el.textContent = text; // Ensure exact final text
      }
    }
    requestAnimationFrame(step);
  }

  if (!prefersReduced && 'IntersectionObserver' in window) {
    var factDDs = document.querySelectorAll('.fact-strip dd');
    if (factDDs.length > 0) {
      var counterObserver = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            animateCounter(entry.target);
            counterObserver.unobserve(entry.target);
          }
        });
      }, { threshold: 0.5 });
      factDDs.forEach(function (dd) { counterObserver.observe(dd); });
    }
  }

  // -------------------------------------------------------
  // 8. Typed text effect on hero tagline
  // -------------------------------------------------------
  if (!prefersReduced) {
    var tagline = document.querySelector('.hero-tagline');
    if (tagline && tagline.getAttribute('data-typed') !== 'done') {
      var fullText = tagline.textContent.trim();
      tagline.textContent = '';
      tagline.setAttribute('data-typed', 'done');

      // Create cursor
      var cursor = document.createElement('span');
      cursor.className = 'typed-cursor';
      cursor.innerHTML = '&nbsp;';

      var charIndex = 0;
      var speed = 45; // ms per character

      function typeChar() {
        if (charIndex < fullText.length) {
          tagline.textContent = fullText.substring(0, charIndex + 1);
          tagline.appendChild(cursor);
          charIndex++;
          setTimeout(typeChar, speed);
        } else {
          // Remove cursor after a delay
          setTimeout(function () {
            if (cursor.parentNode) cursor.parentNode.removeChild(cursor);
          }, 2000);
        }
      }

      // Start after a brief delay for page load
      setTimeout(typeChar, 600);
    }
  }

})();
