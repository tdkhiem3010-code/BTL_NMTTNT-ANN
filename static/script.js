// ===============================
// DASHBOARD ANIMATION
// ===============================

document.addEventListener("DOMContentLoaded", () => {

    animateCounters();

    animateProgressBars();

    revealCards();

    startClock();

    setupFormLoading();

});


// ===============================
// KPI COUNTER
// ===============================

function animateCounters() {

    const counters = document.querySelectorAll(".counter");

    counters.forEach(counter => {

        const target =
            parseFloat(counter.dataset.target);

        let current = 0;

        const increment = target / 60;

        const timer = setInterval(() => {

            current += increment;

            if (current >= target) {

                current = target;

                clearInterval(timer);

            }

            if (
                counter.dataset.type === "percent"
            ) {

                counter.innerText =
                    current.toFixed(2) + "%";

            }
            else {

                counter.innerText =
                    Math.floor(current);

            }

        }, 20);

    });

}


// ===============================
// PROGRESS BAR ANIMATION
// ===============================

function animateProgressBars() {

    const bars =
        document.querySelectorAll(".progress-bar");

    bars.forEach(bar => {

        const width =
            bar.style.width;

        bar.style.width = "0%";

        setTimeout(() => {

            bar.style.width = width;

        }, 300);

    });

}


// ===============================
// CARD REVEAL
// ===============================

function revealCards() {

    const cards =
        document.querySelectorAll(".card");

    cards.forEach((card, index) => {

        card.style.opacity = "0";

        card.style.transform =
            "translateY(20px)";

        setTimeout(() => {

            card.style.transition =
                "all .6s ease";

            card.style.opacity = "1";

            card.style.transform =
                "translateY(0px)";

        }, index * 150);

    });

}


// ===============================
// LIVE CLOCK
// ===============================

function startClock() {

    const clock =
        document.getElementById("clock");

    if (!clock) return;

    setInterval(() => {

        const now = new Date();

        clock.innerHTML =
            now.toLocaleString();

    }, 1000);

}


// ===============================
// LOADING BUTTON
// ===============================

function setupFormLoading() {

    const form =
        document.querySelector("form");

    const button =
        document.querySelector(".btn");

    const overlay =
        document.getElementById(
            "loadingOverlay"
        );

    if (!form) return;

    form.addEventListener(
        "submit",
        () => {

            if (overlay) {

                overlay.style.display =
                    "flex";

            }

            if (button) {

                button.disabled = true;

                button.innerHTML =
                    "Analyzing...";

            }

        }
    );

}