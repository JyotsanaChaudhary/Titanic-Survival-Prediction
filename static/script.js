// =============================
// Smooth Fade Animation
// =============================

window.addEventListener("load", () => {

    document.body.classList.add("loaded");

});


// =============================
// Predict Button Animation
// =============================

const form = document.querySelector("form");

const button = document.querySelector("button");

if(form){

    form.addEventListener("submit",()=>{

        button.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Predicting...';

        button.disabled = true;

    });

}



// =============================
// Scroll Animation
// =============================

const observer = new IntersectionObserver((entries)=>{

    entries.forEach(entry=>{

        if(entry.isIntersecting){

            entry.target.classList.add("show");

        }

    });

});

document.querySelectorAll(".result-card,.chart-card,.form-card").forEach((el)=>{

    observer.observe(el);

});