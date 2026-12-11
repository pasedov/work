/* ==========================================================================
   ООО «Стерильный мир» — общий скрипт сайта
   ========================================================================== */
(function () {
  'use strict';

  /* ---------- мобильное меню ---------- */
  var burger = document.querySelector('.burger');
  var nav = document.querySelector('.nav');
  if (burger && nav) {
    burger.addEventListener('click', function () {
      nav.classList.toggle('open');
      burger.classList.toggle('open');
      document.body.classList.toggle('nav-open');
    });
    // закрытие при клике по ссылке
    nav.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () {
        nav.classList.remove('open');
        burger.classList.remove('open');
        document.body.classList.remove('nav-open');
      });
    });
  }

  /* ---------- год в подвале ---------- */
  document.querySelectorAll('[data-year]').forEach(function (el) {
    el.textContent = String(new Date().getFullYear());
  });

  /* ---------- плавное появление ---------- */
  var rvs = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window && rvs.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) {
          e.target.classList.add('in');
          io.unobserve(e.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    rvs.forEach(function (el) { io.observe(el); });
  } else {
    rvs.forEach(function (el) { el.classList.add('in'); });
  }

  /* ---------- аккордеон (FAQ) ---------- */
  document.querySelectorAll('.acc-item').forEach(function (item) {
    var q = item.querySelector('.acc-q');
    if (!q) return;
    q.addEventListener('click', function () {
      var a = item.querySelector('.acc-a');
      var isOpen = item.classList.contains('open');
      // закрыть остальные в том же блоке
      var parent = item.parentElement;
      parent.querySelectorAll('.acc-item.open').forEach(function (o) {
        o.classList.remove('open');
        var oa = o.querySelector('.acc-a');
        if (oa) oa.style.maxHeight = null;
      });
      if (!isOpen) {
        item.classList.add('open');
        if (a) a.style.maxHeight = a.scrollHeight + 'px';
      }
    });
  });

  /* ---------- формы захвата ---------- */
  document.querySelectorAll('form[data-capture]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!validateForm(form)) return;

      // имитация отправки (статический сайт — без бэкенда)
      var btn = form.querySelector('button[type="submit"]');
      var ok = form.querySelector('.form-ok');
      if (btn) {
        btn.disabled = true;
        var old = btn.innerHTML;
        btn.innerHTML = 'Отправка…';
        setTimeout(function () {
          btn.disabled = false;
          btn.innerHTML = old;
          if (ok) ok.classList.add('show');
          form.reset();
          // скрыть сообщение через некоторое время
          setTimeout(function () {
            if (ok) ok.classList.remove('show');
          }, 6000);
        }, 700);
      }
    });
  });

  function validateForm(form) {
    var valid = true;
    form.querySelectorAll('[data-required]').forEach(function (input) {
      var field = input.closest('.field');
      var val = input.value.trim();
      var invalid = !val;
      // для email — простая проверка
      if (!invalid && input.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val)) {
        invalid = true;
      }
      if (!invalid && input.type === 'tel') {
        var digits = val.replace(/\D/g, '');
        if (digits.length < 6) invalid = true;
      }
      if (field) {
        if (invalid) {
          field.classList.add('invalid');
          valid = false;
        } else {
          field.classList.remove('invalid');
        }
      }
    });
    if (!valid) {
      var firstErr = form.querySelector('.field.invalid input, .field.invalid textarea, .field.invalid select');
      if (firstErr) firstErr.focus();
    }
    return valid;
  }

  // сброс ошибок при вводе
  document.querySelectorAll('[data-required]').forEach(function (input) {
    input.addEventListener('input', function () {
      var field = input.closest('.field');
      if (field) field.classList.remove('invalid');
    });
  });
})();
