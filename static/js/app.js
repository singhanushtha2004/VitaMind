document.addEventListener("DOMContentLoaded", function () {

    const search = document.getElementById("symptomSearch");

    if (!search) return;
    search.addEventListener("keyup", function () {

        const value = this.value.toLowerCase();
        const labels = document.querySelectorAll("#selectedSymptoms label");

        labels.forEach(function(label){

            if(label.innerText.toLowerCase().includes(value))
                label.style.display="block";

            else
                label.style.display="none";
        });

    });

});