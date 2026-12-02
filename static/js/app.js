document.addEventListener('DOMContentLoaded', () => {
  const toggle = document.querySelector('.menu-toggle');
  const nav = document.querySelector('.main-nav');
  if (toggle && nav) toggle.addEventListener('click', () => { nav.classList.toggle('is-open'); nav.style.display = nav.classList.contains('is-open') ? 'flex' : ''; });
});
