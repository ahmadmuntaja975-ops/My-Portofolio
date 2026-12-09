
/* Ahmad Muntaja Zubair — portfolio interactions */

document.addEventListener("DOMContentLoaded", () => {

  // MOBILE NAVIGATION

  const menuBtn = document.getElementById("menu-btn");
  const navLinks = document.getElementById("nav-links");

  if (menuBtn && navLinks) {

    menuBtn.addEventListener("click", () => {

      const isOpen = navLinks.classList.toggle("active");

      menuBtn.setAttribute("aria-expanded", String(isOpen));

      menuBtn.setAttribute(
        "aria-label",
        isOpen ? "Close navigation" : "Open navigation"
      );

    });

    navLinks.querySelectorAll("a").forEach((link) => {

      link.addEventListener("click", () => {

        navLinks.classList.remove("active");

        menuBtn.setAttribute("aria-expanded", "false");

        menuBtn.setAttribute("aria-label", "Open navigation");

      });

    });

    document.addEventListener("click", (event) => {

      if (
        !navLinks.contains(event.target) &&
        !menuBtn.contains(event.target)
      ) {

        navLinks.classList.remove("active");

        menuBtn.setAttribute("aria-expanded", "false");

        menuBtn.setAttribute("aria-label", "Open navigation");

      }

    });

  }


  // TYPING ANIMATION

  const typingElement = document.getElementById("typing");

  const phrases = [
    "Artificial Intelligence",
    "Web Development",
    "Creative Coding",
    "Machine Learning"
  ];

  let phraseIndex = 0;

  let charIndex = 0;

  let deleting = false;


  function typeText() {

    if (!typingElement) return;

    const phrase = phrases[phraseIndex];

    charIndex += deleting ? -1 : 1;

    typingElement.textContent = phrase.slice(0, charIndex);

    let delay = deleting ? 42 : 78;

    if (!deleting && charIndex === phrase.length) {

      deleting = true;

      delay = 1250;

    } else if (deleting && charIndex === 0) {

      deleting = false;

      phraseIndex = (phraseIndex + 1) % phrases.length;

      delay = 350;

    }

    window.setTimeout(typeText, delay);

  }

  if (typingElement) {
    window.setTimeout(typeText, 500);
  }


  // SCROLL REVEAL ANIMATION

  const revealTargets = document.querySelectorAll(
    ".section-heading, .about-copy, .info-card, .skill-card, .project-card, .service-card, .contact-details, .contact-form"
  );

  revealTargets.forEach((element) => {
    element.classList.add("reveal");
  });


  if ("IntersectionObserver" in window) {

    const revealObserver = new IntersectionObserver(
      (entries, observer) => {

        entries.forEach((entry) => {

          if (entry.isIntersecting) {

            entry.target.classList.add("visible");

            observer.unobserve(entry.target);

          }

        });

      },
      {
        threshold: 0.12
      }
    );

    revealTargets.forEach((element) => {
      revealObserver.observe(element);
    });

  } else {

    revealTargets.forEach((element) => {
      element.classList.add("visible");
    });

  }


  // SKILLS ANIMATION

  const skillsSection = document.getElementById("skills");

  if (
    skillsSection &&
    "IntersectionObserver" in window
  ) {

    const skillsObserver = new IntersectionObserver(
      (entries, observer) => {

        if (entries.some((entry) => entry.isIntersecting)) {

          skillsSection.classList.add("skills-animate");

          observer.disconnect();

        }

      },
      {
        threshold: 0.2
      }
    );

    skillsObserver.observe(skillsSection);

  } else if (skillsSection) {

    skillsSection.classList.add("skills-animate");

  }


  // ACTIVE NAVIGATION LINK

  const sections = document.querySelectorAll("main section[id]");

  const navItems = document.querySelectorAll("#nav-links a");

  if ("IntersectionObserver" in window) {

    const sectionObserver = new IntersectionObserver(
      (entries) => {

        entries.forEach((entry) => {

          if (entry.isIntersecting) {

            navItems.forEach((link) => {

              const active =
                link.getAttribute("href") ===
                `#${entry.target.id}`;

              link.classList.toggle("active-link", active);

            });

          }

        });

      },
      {
        rootMargin: "-30% 0px -60% 0px"
      }
    );

    sections.forEach((section) => {
      sectionObserver.observe(section);
    });

  }


  // MESSAGE CHARACTER COUNTER

  const messageBox = document.getElementById("message");

  const charCount = document.getElementById("char-count");

  if (messageBox && charCount) {

    const updateCount = () => {

      charCount.textContent =
        `${messageBox.value.length} / 500 characters`;

    };

    messageBox.addEventListener("input", updateCount);

    updateCount();

  }


  // CONTACT FORM

  // This form uses the visitor's email app.
  // No backend or message storage is configured.

  const contactForm = document.getElementById("contact-form");

  const formStatus = document.getElementById("form-status");

  if (contactForm) {

    contactForm.addEventListener("submit", (event) => {

      event.preventDefault();

      if (!contactForm.reportValidity()) return;

      const name =
        document.getElementById("name").value.trim();

      const senderEmail =
        document.getElementById("email").value.trim();

      const subject =
        document.getElementById("subject").value.trim();

      const message =
        document.getElementById("message").value.trim();


      const body =
        `Name: ${name}\nEmail: ${senderEmail}\n\n${message}`;


      const mailto =
        `mailto:ahmadmuntaja975@gmail.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;


      if (formStatus) {

        formStatus.textContent =
          "Your email app should open with the message ready to send.";

      }

      window.location.href = mailto;

    });

  }


  // SCROLL TO TOP BUTTON

  const topBtn = document.getElementById("top-btn");

  if (topBtn) {

    const updateTopButton = () => {

      topBtn.classList.toggle("show", window.scrollY > 420);

    };

    window.addEventListener(
      "scroll",
      updateTopButton,
      { passive: true }
    );

    updateTopButton();

    topBtn.addEventListener("click", () => {

      window.scrollTo({
        top: 0,
        behavior: "smooth"
      });

    });

  }


  // AUTOMATIC FOOTER YEAR

  const year = document.getElementById("current-year");

  if (year) {

    year.textContent = new Date().getFullYear();

  }

});
