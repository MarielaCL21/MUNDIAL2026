function loading() {
    document.getElementById("loading").style.display = "block";
}

const slider = document.querySelector('input[type="range"]');
const text = document.getElementById("valor");

slider.addEventListener("input", function () {
    text.innerHTML = "Sorpresa: " + this.value;
});