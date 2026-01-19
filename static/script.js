// Slider Logic
const radios = document.querySelectorAll('input[name="slide"]');

if (radios.length > 0) {
    let currentIndex = 0;
    let interval;

    function showSlide(index) {
        radios[index].checked = true;
    }

    function nextSlide() {
        currentIndex = (currentIndex + 1) % radios.length;
        showSlide(currentIndex);
    }

    function startSlider() {
        interval = setInterval(nextSlide, 4000);
    }

    function stopSlider() {
        clearInterval(interval);
    }

    startSlider();

    radios.forEach((radio, index) => {
        radio.addEventListener("change", () => {
            currentIndex = index;
            stopSlider();
            startSlider();
        });
    });
}

// Simple Click Confirmation for Products on Home Page
const products = document.querySelectorAll('.container, .container1, .container2');
products.forEach(product => {
    product.addEventListener('click', () => {
        // Just a visual effect or console log
        console.log("Product clicked");
    });
});
// Function to handle Pack Selection
function selectPack(element, name, price) {
    // 1. Remove 'active-pack' class from ALL cards
    const allCards = document.querySelectorAll('.pack-card');
    allCards.forEach(card => card.classList.remove('active-pack'));

    // 2. Add 'active-pack' class to the CLICKED card
    element.classList.add('active-pack');

    // 3. Update the Bottom Summary Section
    document.getElementById('summary-name').innerText = name;
    document.getElementById('summary-price').innerText = "₹" + price;
}
