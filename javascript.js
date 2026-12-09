/* =====================================
   MOBILE NAVIGATION
===================================== */

const menuToggle = document.getElementById("menuToggle");
const navLinks = document.getElementById("navLinks");
const navItems = document.querySelectorAll(".nav-link");

if (menuToggle && navLinks) {

    menuToggle.addEventListener("click", () => {
        navLinks.classList.toggle("open");
    });

    navItems.forEach((link) => {

        link.addEventListener("click", () => {
            navLinks.classList.remove("open");
        });

    });

}


/* =====================================
   TYPING ANIMATION
===================================== */

const typingElement = document.getElementById("typing");

const words = [
    "Artificial Intelligence",
    "Web Development",
    "Programming",
    "Creative Technology"
];

let wordIndex = 0;
let characterIndex = 0;
let deleting = false;

function typeEffect() {

    if (!typingElement) return;

    const currentWord = words[wordIndex];

    if (deleting) {

        characterIndex--;

    } else {

        characterIndex++;

    }

    typingElement.textContent = currentWord.substring(0, characterIndex);

    let delay = deleting ? 45 : 85;

    if (!deleting && characterIndex === currentWord.length) {

        deleting = true;
        delay = 1300;

    } else if (deleting && characterIndex === 0) {

        deleting = false;
        wordIndex = (wordIndex + 1) % words.length;
        delay = 400;

    }

    setTimeout(typeEffect, delay);
}

if (typingElement) {
    typeEffect();
}


/* =====================================
   SCROLL REVEAL ANIMATION
===================================== */

const revealElements = document.querySelectorAll(".reveal");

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

    revealElements.forEach((element) => {
        revealObserver.observe(element);
    });

} else {

    revealElements.forEach((element) => {
        element.classList.add("visible");
    });

}


/* =====================================
   ACTIVE NAVIGATION LINK
===================================== */

const pageSections = document.querySelectorAll("main section[id]");

function updateActiveNavigation() {

    let currentSection = "home";

    pageSections.forEach((section) => {

        const sectionTop = section.offsetTop - 150;
        const sectionBottom = sectionTop + section.offsetHeight;

        if (
            window.scrollY >= sectionTop &&
            window.scrollY < sectionBottom
        ) {

            currentSection = section.getAttribute("id");

        }

    });

    navItems.forEach((link) => {

        link.classList.remove("active");

        if (link.getAttribute("href") === `#${currentSection}`) {

            link.classList.add("active");

        }

    });

}


/* =====================================
   SCROLL TO TOP BUTTON
===================================== */

const scrollTopButton = document.getElementById("scrollTop");

function handleScroll() {

    updateActiveNavigation();

    if (scrollTopButton) {

        if (window.scrollY > 400) {

            scrollTopButton.classList.add("show");

        } else {

            scrollTopButton.classList.remove("show");

        }

    }

}

window.addEventListener("scroll", handleScroll);

if (scrollTopButton) {

    scrollTopButton.addEventListener("click", () => {

        window.scrollTo({
            top: 0,
            behavior: "smooth"
        });

    });

}


/* =====================================
   CURRENT YEAR
===================================== */

const yearElement = document.getElementById("year");

if (yearElement) {

    yearElement.textContent = new Date().getFullYear();

}


/* =====================================
   IMAGE FALLBACK
===================================== */

const profileImage = document.querySelector(".profile-image img");

if (profileImage) {

    profileImage.addEventListener("error", () => {

        profileImage.alt = "Profile image could not be loaded";

        profileImage.style.display = "none";

    });

}


/* =====================================
   INITIAL PAGE SETUP
===================================== */

document.addEventListener("DOMContentLoaded", () => {

    handleScroll();

});