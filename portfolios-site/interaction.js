
// hamburger tool for phone//
const navToggle = document.querySelector(".nav-toggel");
const navLinks = document.querySelector(".nav-links");

navToggle.addEventListner("click", () => {
    navLinks.classList.toggle("nav-open")
});

document.getElement("year").textContent = new Date().getFullYear();