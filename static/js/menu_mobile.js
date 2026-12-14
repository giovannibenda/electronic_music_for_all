const menu_icon_mobile = document.querySelector(".menu_icon");
const menu_icon_closed_mobile = document.querySelector(".menu");
menu_icon_mobile.addEventListener("click", () => {
    menu_icon_mobile.classList.toggle("active");
    menu_icon_closed_mobile.classList.toggle("active");
});
