// ============================================================
//  Project : Event Management Website
//  File    : static/js/script.js  (Global JS)
//  Student : ___________________________  Roll: ___________
//  Date    : April 2025
// ============================================================

document.addEventListener("DOMContentLoaded", function () {

  // ── Navbar scroll shadow ──────────────────────────────────────
  const navbar = document.getElementById("navbar");
  if (navbar) {
    window.addEventListener("scroll", function () {
      navbar.classList.toggle("scrolled", window.scrollY > 20);
    });
  }

  // ── Mobile nav toggle ─────────────────────────────────────────
  const navToggle = document.getElementById("navToggle");
  const navLinks  = document.getElementById("navLinks");

  if (navToggle && navLinks) {
    navToggle.addEventListener("click", function () {
      const isOpen = navLinks.classList.toggle("open");
      navToggle.setAttribute("aria-expanded", isOpen);
    });

    // Close nav when a link is tapped on mobile
    navLinks.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        navLinks.classList.remove("open");
      });
    });

    // Close when clicking outside
    document.addEventListener("click", function (e) {
      if (!navbar.contains(e.target)) {
        navLinks.classList.remove("open");
      }
    });
  }

  // ── Auto-dismiss flash messages after 5 s ────────────────────
  document.querySelectorAll(".flash").forEach(function (el) {
    setTimeout(function () {
      el.style.transition = "opacity .4s";
      el.style.opacity = "0";
      setTimeout(function () { el.remove(); }, 450);
    }, 5000);
  });

  // ── Animate RSVP bars on page load ───────────────────────────
  // Start at 0-width, then transition to the set width so it plays visibly
  document.querySelectorAll(".rsvp-fill").forEach(function (bar) {
    const target = bar.style.width;
    bar.style.width = "0";
    requestAnimationFrame(function () {
      setTimeout(function () {
        bar.style.transition = "width .8s cubic-bezier(.4,0,.2,1)";
        bar.style.width = target;
      }, 200);
    });
  });

  // ── Simple form field focus labelling ────────────────────────
  document.querySelectorAll("input, select, textarea").forEach(function (el) {
    el.addEventListener("focus", function () {
      const label = this.closest(".form-group")?.querySelector("label");
      if (label) label.style.color = "var(--clr-primary)";
    });
    el.addEventListener("blur", function () {
      const label = this.closest(".form-group")?.querySelector("label");
      if (label) label.style.color = "";
    });
  });

});
