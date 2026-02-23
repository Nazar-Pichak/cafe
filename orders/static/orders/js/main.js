
document.addEventListener("DOMContentLoaded", function () {

    const drinkSelect = document.getElementById("id_drink");
    const typeSelect = document.getElementById("id_drink_type");

    const allOptions = Array.from(typeSelect.options);

    function resetTypes() {
        typeSelect.innerHTML = "";
        typeSelect.appendChild(allOptions[0]); // placeholder
        typeSelect.disabled = true;
    }

    function filterTypes() {
        const drinkId = drinkSelect.value;

        resetTypes();

        if (!drinkId) return;

        allOptions.forEach(option => {
            if (!option.dataset.drink) return;

            if (option.dataset.drink === drinkId) {
                typeSelect.appendChild(option);
            }
        });

        typeSelect.disabled = false;
    }

    drinkSelect.addEventListener("change", filterTypes);

    // Initial reset
    resetTypes();

});