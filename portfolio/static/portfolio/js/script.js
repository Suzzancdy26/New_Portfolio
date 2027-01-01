/* ==========================================================================
   Sujan Chaudhary — Portfolio Interactions & Animations
   Vanilla ES6+ · Intersection Observer · Accessible Controls
   ========================================================================== */

(() => {
  'use strict';

  const prefersReducedMotion = window.matchMedia(
    '(prefers-reduced-motion: reduce)'
  ).matches;

  /* ---------- Helpers ---------- */
  const qs = (sel, root = document) => root.querySelector(sel);
  const qsa = (sel, root = document) => Array.from(root.querySelectorAll(sel));

  let toastTimer = null;
  function showToast(message) {
    const toast = qs('#toast');
    const toastText = qs('#toast-text');
    if (!toast || !toastText) return;

    toastText.textContent = message;
    toast.hidden = false;
    requestAnimationFrame(() => toast.classList.add('is-visible'));

    if (toastTimer) clearTimeout(toastTimer);
    toastTimer = setTimeout(() => {
      toast.classList.remove('is-visible');
      setTimeout(() => {
        if (!toast.classList.contains('is-visible')) toast.hidden = true;
      }, 260);
    }, 3600);
  }

  /* ---------- 1. Sticky Navbar Blur & Back-to-Top Progress Ring ---------- */
  const navbar = qs('#navbar');
  const backToTop = qs('#back-to-top');
  const progressCircle = qs('.progress-ring__circle');
  const RING_CIRCUMFERENCE = 2 * Math.PI * 21; // r = 21

  if (progressCircle) {
    progressCircle.style.strokeDasharray = `${RING_CIRCUMFERENCE}`;
    progressCircle.style.strokeDashoffset = `${RING_CIRCUMFERENCE}`;
  }

  let scrollTicking = false;
  function updateScrollUI() {
    const scrollY = window.scrollY || window.pageYOffset;
    if (navbar) {
      navbar.classList.toggle('is-scrolled', scrollY > 28);
    }
    if (backToTop) {
      backToTop.classList.toggle('is-visible', scrollY > 420);
    }
    if (progressCircle) {
      const docHeight =
        document.documentElement.scrollHeight - window.innerHeight;
      const ratio = docHeight > 0 ? Math.min(scrollY / docHeight, 1) : 0;
      progressCircle.style.strokeDashoffset = `${
        RING_CIRCUMFERENCE * (1 - ratio)
      }`;
    }
    scrollTicking = false;
  }

  window.addEventListener(
    'scroll',
    () => {
      if (!scrollTicking) {
        requestAnimationFrame(updateScrollUI);
        scrollTicking = true;
      }
    },
    { passive: true }
  );
  updateScrollUI();

  if (backToTop) {
    backToTop.addEventListener('click', () => {
      window.scrollTo({
        top: 0,
        behavior: prefersReducedMotion ? 'auto' : 'smooth',
      });
    });
  }

  /* ---------- 2. Responsive Mobile Menu ---------- */
  const navToggle = qs('#nav-toggle');
  const mobileMenu = qs('#mobile-menu');
  const mobileLinks = qsa('.mobile-link');

  function setMobileMenu(open) {
    if (!navToggle || !mobileMenu) return;
    navToggle.classList.toggle('is-open', open);
    navToggle.setAttribute('aria-expanded', String(open));
    mobileMenu.classList.toggle('is-open', open);
    mobileMenu.setAttribute('aria-hidden', String(!open));
    document.body.classList.toggle('menu-open', open);
  }

  if (navToggle && mobileMenu) {
    navToggle.addEventListener('click', () => {
      const isOpen = navToggle.classList.contains('is-open');
      setMobileMenu(!isOpen);
    });

    mobileLinks.forEach((link) => {
      link.addEventListener('click', () => setMobileMenu(false));
    });

    const mobileCta = qs('.mobile-menu__footer a');
    if (mobileCta) {
      mobileCta.addEventListener('click', () => setMobileMenu(false));
    }

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && mobileMenu.classList.contains('is-open')) {
        setMobileMenu(false);
        navToggle.focus();
      }
    });

    window.addEventListener('resize', () => {
      if (window.innerWidth > 992 && mobileMenu.classList.contains('is-open')) {
        setMobileMenu(false);
      }
    });
  }

  /* ---------- 3. Active Section Highlighting (Intersection Observer) ---------- */
  const navLinks = qsa('.nav-link, .mobile-link');
  const observedSections = qsa('main section[id]');

  function setActiveSection(id) {
    navLinks.forEach((link) => {
      const isMatch = link.dataset.section === id;
      link.classList.toggle('is-active', isMatch);
    });
  }

  if ('IntersectionObserver' in window && observedSections.length) {
    const spyObserver = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            const targetId =
              entry.target.id === 'education' ? 'achievements' : entry.target.id;
            const exactExists = navLinks.some(
              (l) => l.dataset.section === entry.target.id && l.classList.contains('nav-link')
            );
            setActiveSection(exactExists ? entry.target.id : targetId);
          }
        });
      },
      {
        rootMargin: '-32% 0px -55% 0px',
        threshold: 0,
      }
    );

    observedSections.forEach((sec) => spyObserver.observe(sec));
  }

  /* ---------- 4. Rotating Role Typewriter ---------- */
  const roleEl = qs('#rotating-role');
  if (roleEl && !prefersReducedMotion) {
    const roles = (roleEl.dataset.roles || '')
      .split('|')
      .map((r) => r.trim())
      .filter(Boolean);

    if (roles.length > 1) {
      let roleIdx = 0;
      let charIdx = roles[0].length;
      let isDeleting = false;

      const tick = () => {
        const current = roles[roleIdx];
        if (!isDeleting) {
          charIdx += 1;
          roleEl.textContent = current.slice(0, charIdx);
          if (charIdx >= current.length) {
            isDeleting = true;
            setTimeout(tick, 1850);
            return;
          }
          setTimeout(tick, 68);
        } else {
          charIdx -= 1;
          roleEl.textContent = current.slice(0, charIdx);
          if (charIdx <= 0) {
            isDeleting = false;
            roleIdx = (roleIdx + 1) % roles.length;
            setTimeout(tick, 320);
            return;
          }
          setTimeout(tick, 38);
        }
      };

      setTimeout(() => {
        isDeleting = true;
        tick();
      }, 2100);
    }
  }

  /* ---------- 5. Scroll-Triggered Reveals & Animated Skill Bars ---------- */
  const revealEls = qsa('.reveal');
  const skillFills = qsa('.skill-bar__fill');

  function activateSkillBar(bar) {
    const pct = Number(bar.dataset.level || 0);
    bar.style.width = `${Math.max(0, Math.min(pct, 100))}%`;
  }

  if (prefersReducedMotion || !('IntersectionObserver' in window)) {
    revealEls.forEach((el) => el.classList.add('is-visible'));
    skillFills.forEach(activateSkillBar);
  } else {
    const revealObserver = new IntersectionObserver(
      (entries, observer) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          const delay = Number(entry.target.dataset.delay || 0);
          entry.target.style.transitionDelay = `${Math.min(delay, 420)}ms`;
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        });
      },
      { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }
    );

    revealEls.forEach((el) => revealObserver.observe(el));

    const skillObserver = new IntersectionObserver(
      (entries, observer) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          activateSkillBar(entry.target);
          observer.unobserve(entry.target);
        });
      },
      { threshold: 0.25 }
    );

    skillFills.forEach((bar) => skillObserver.observe(bar));
  }

  /* ---------- 6. Project Filtering ---------- */
  const filterBtns = qsa('.filter-btn');
  const projectCards = qsa('.project-card');
  const projectsEmpty = qs('#projects-empty');

  filterBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      const filter = btn.dataset.filter || 'all';

      filterBtns.forEach((b) => {
        const active = b === btn;
        b.classList.toggle('is-active', active);
        b.setAttribute('aria-selected', String(active));
      });

      let visibleCount = 0;
      projectCards.forEach((card) => {
        const match = filter === 'all' || card.dataset.category === filter;
        card.classList.toggle('is-hidden', !match);
        if (match) {
          visibleCount += 1;
          card.classList.add('is-visible');
        }
      });

      if (projectsEmpty) {
        projectsEmpty.hidden = visibleCount > 0;
      }
    });
  });

  /* ---------- 7. Interactive Project Detail Modal ---------- */
  const modal = qs('#project-modal');
  const modalCloseBtn = qs('#modal-close-btn');
  let lastFocusedEl = null;

  function openProjectModal(btn) {
    if (!modal) return;
    lastFocusedEl = btn;

    qs('#modal-project-number').textContent = btn.dataset.projectNumber || '';
    qs('#modal-project-category').textContent = btn.dataset.projectCategory || '';
    qs('#modal-project-title').textContent = btn.dataset.projectTitle || '';
    qs('#modal-project-description').textContent = btn.dataset.projectDesc || '';

    const highlightsEl = qs('#modal-project-highlights');
    highlightsEl.innerHTML = '';
    (btn.dataset.projectHighlights || '')
      .split('|')
      .map((s) => s.trim())
      .filter(Boolean)
      .forEach((text) => {
        const li = document.createElement('li');
        li.textContent = text;
        highlightsEl.appendChild(li);
      });

    const techEl = qs('#modal-project-tech');
    techEl.innerHTML = '';
    (btn.dataset.projectTech || '')
      .split('|')
      .map((s) => s.trim())
      .filter(Boolean)
      .forEach((tech) => {
        const span = document.createElement('span');
        span.className = 'tech-tag';
        span.textContent = tech;
        techEl.appendChild(span);
      });

    const liveUrl = (btn.dataset.projectLive || '').trim();
    const githubUrl = (btn.dataset.projectGithub || '').trim();
    const noteEl = qs('#modal-project-note');
    const actionsEl = qs('#modal-project-actions');
    actionsEl.innerHTML = '';

    if (liveUrl) {
      const a = document.createElement('a');
      a.href = liveUrl;
      a.target = '_blank';
      a.rel = 'noopener noreferrer';
      a.className = 'btn btn--sm btn--pear';
      a.textContent = 'Open Live Demo';
      actionsEl.appendChild(a);
    }

    if (githubUrl) {
      const a = document.createElement('a');
      a.href = githubUrl;
      a.target = '_blank';
      a.rel = 'noopener noreferrer';
      a.className = 'btn btn--sm btn--ghost';
      a.textContent = 'View on GitHub';
      actionsEl.appendChild(a);
    }

    const contactBtn = document.createElement('a');
    contactBtn.href = '#contact';
    contactBtn.className = liveUrl ? 'btn btn--sm btn--ghost' : 'btn btn--sm btn--pear';
    contactBtn.textContent = 'Discuss This Project';
    contactBtn.addEventListener('click', closeProjectModal);
    actionsEl.appendChild(contactBtn);

    noteEl.hidden = Boolean(liveUrl && githubUrl);

    modal.hidden = false;
    modal.setAttribute('aria-hidden', 'false');
    document.body.classList.add('modal-open');
    requestAnimationFrame(() => modal.classList.add('is-open'));
    if (modalCloseBtn) modalCloseBtn.focus();
  }

  function closeProjectModal() {
    if (!modal || modal.hidden) return;
    modal.classList.remove('is-open');
    modal.setAttribute('aria-hidden', 'true');
    document.body.classList.remove('modal-open');
    setTimeout(() => {
      if (!modal.classList.contains('is-open')) modal.hidden = true;
    }, 240);
    if (lastFocusedEl && typeof lastFocusedEl.focus === 'function') {
      lastFocusedEl.focus();
    }
  }

  qsa('.js-open-project').forEach((btn) => {
    btn.addEventListener('click', () => openProjectModal(btn));
  });

  if (modal && modalCloseBtn) {
    modalCloseBtn.addEventListener('click', closeProjectModal);
    modal.addEventListener('click', (e) => {
      if (e.target === modal) closeProjectModal();
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && !modal.hidden) {
        closeProjectModal();
      }
    });
  }

  /* ---------- 8. Placeholder Link Feedback ---------- */
  qsa('[data-placeholder-msg]').forEach((el) => {
    el.addEventListener('click', () => {
      showToast(el.dataset.placeholderMsg);
    });
  });

  /* ---------- 9. Interactive Contact Form (Django CSRF + Validation) ---------- */
  const contactForm = qs('#contact-form');
  const feedbackEl = qs('#form-feedback');
  const submitBtn = qs('#submit-btn');

  function setFormFeedback(type, text) {
    if (!feedbackEl) return;
    feedbackEl.className = `form-alert form-alert--${type}`;
    feedbackEl.textContent = text;
    feedbackEl.hidden = false;
  }

  function clearFieldErrors() {
    qsa('.form-group', contactForm).forEach((g) => g.classList.remove('has-error'));
    qsa('.field-error', contactForm).forEach((e) => {
      e.textContent = '';
    });
  }

  function showFieldError(fieldName, message) {
    const errEl = qs(`#error-${fieldName}`);
    if (errEl) {
      errEl.textContent = message;
      const group = errEl.closest('.form-group');
      if (group) group.classList.add('has-error');
    }
  }

  function getCsrfToken() {
    const input = qs('input[name="csrfmiddlewaretoken"]', contactForm);
    return input ? input.value : '';
  }

  function validateClientSide(formData) {
    const errors = {};
    const name = String(formData.get('full_name') || '').trim();
    const email = String(formData.get('email') || '').trim();
    const subject = String(formData.get('subject') || '').trim();
    const message = String(formData.get('message') || '').trim();
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

    if (name.length < 2) {
      errors.full_name = ['Please enter at least 2 characters for your name.'];
    }
    if (!emailRegex.test(email)) {
      errors.email = ['Please enter a valid email address.'];
    }
    if (subject.length < 3) {
      errors.subject = ['Please enter a subject of at least 3 characters.'];
    }
    if (message.length < 10) {
      errors.message = ['Please share at least 10 characters in your message.'];
    }
    return errors;
  }

  if (contactForm && submitBtn) {
    // Clear individual field error as user edits
    qsa('input, textarea', contactForm).forEach((field) => {
      field.addEventListener('input', () => {
        const group = field.closest('.form-group');
        const err = qs(`#error-${field.name}`);
        if (group) group.classList.remove('has-error');
        if (err) err.textContent = '';
      });
    });

    contactForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      clearFieldErrors();
      if (feedbackEl) feedbackEl.hidden = true;

      const formData = new FormData(contactForm);
      const clientErrors = validateClientSide(formData);
      if (Object.keys(clientErrors).length > 0) {
        Object.entries(clientErrors).forEach(([field, msgs]) => {
          showFieldError(field, msgs[0]);
        });
        setFormFeedback('error', 'Please review the highlighted fields before sending.');
        return;
      }

      const ajaxUrl = contactForm.dataset.ajaxUrl;
      if (!ajaxUrl) {
        contactForm.submit();
        return;
      }

      submitBtn.disabled = true;
      submitBtn.classList.add('is-loading');

      try {
        const response = await fetch(ajaxUrl, {
          method: 'POST',
          headers: {
            'X-CSRFToken': getCsrfToken(),
            'X-Requested-With': 'XMLHttpRequest',
            Accept: 'application/json',
          },
          body: formData,
          credentials: 'same-origin',
        });

        const payload = await response.json().catch(() => null);

        if (response.ok && payload && payload.ok) {
          contactForm.reset();
          setFormFeedback('success', payload.message);
          showToast('Message received and saved successfully.');
        } else if (payload && payload.errors) {
          Object.entries(payload.errors).forEach(([field, msgs]) => {
            if (Array.isArray(msgs) && msgs.length) {
              showFieldError(field, msgs[0]);
            }
          });
          setFormFeedback(
            'error',
            payload.message || 'Please fix the highlighted fields and try again.'
          );
        } else {
          setFormFeedback(
            'error',
            'Unable to send your message right now. Please try again in a moment.'
          );
        }
      } catch (_err) {
        setFormFeedback(
          'error',
          'Network error — your message could not be delivered. Please try again.'
        );
      } finally {
        submitBtn.disabled = false;
        submitBtn.classList.remove('is-loading');
      }
    });
  }

  /* ---------- 10. Dynamic Copyright Year Fallback ---------- */
  const yearEl = qs('#copyright-year');
  if (yearEl && !yearEl.textContent.trim()) {
    yearEl.textContent = String(new Date().getFullYear());
  }

  /* ---------- 11. Dark / Light Mode Toggle ---------- */
  const themeButtons = qsa('[data-theme-toggle]');
  const metaThemeColor = qs('#meta-theme-color');

  function applyTheme(theme) {
    const next = theme === 'light' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', next);
    if (metaThemeColor) {
      metaThemeColor.setAttribute(
        'content',
        next === 'light' ? '#F3F6EE' : '#111A14'
      );
    }
    themeButtons.forEach((btn) => {
      const isLight = next === 'light';
      btn.setAttribute('aria-pressed', String(isLight));
      btn.setAttribute(
        'aria-label',
        isLight ? 'Switch to dark mode' : 'Switch to light mode'
      );
    });
  }

  const initialTheme =
    document.documentElement.getAttribute('data-theme') || 'dark';
  applyTheme(initialTheme);

  themeButtons.forEach((btn) => {
    btn.addEventListener('click', () => {
      const current =
        document.documentElement.getAttribute('data-theme') === 'light'
          ? 'light'
          : 'dark';
      const next = current === 'light' ? 'dark' : 'light';
      applyTheme(next);
      try {
        localStorage.setItem('sujan-theme', next);
      } catch (_err) {
        // Ignore storage errors in private browsing contexts.
      }
      showToast(
        next === 'light' ? 'Light Sage & Pear mode enabled.' : 'Dark Sage & Pear mode enabled.'
      );
    });
  });
})();
