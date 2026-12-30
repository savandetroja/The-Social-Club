document.addEventListener("DOMContentLoaded", () => {
    // Mobile navbar toggle
    const menuBtn = document.getElementById("mobileMenuBtn");
    const navbar = document.getElementById("siteNavbar");
    if (menuBtn && navbar) {
        menuBtn.addEventListener("click", () => {
            navbar.classList.toggle("mobile-open");
        });
    }

    // Auto-dismiss toasts
    document.querySelectorAll(".toast").forEach((toast) => {
        setTimeout(() => {
            toast.style.opacity = "0";
            setTimeout(() => toast.remove(), 300);
        }, 4500);
    });

    // Confirmation modal for destructive forms
    const modal = document.getElementById("confirmModal");
    const modalText = document.getElementById("confirmModalText");
    const modalConfirm = document.getElementById("confirmModalSubmit");
    const modalCancel = document.getElementById("confirmModalCancel");
    let pendingForm = null;

    if (modal && modalConfirm && modalCancel) {
        document.querySelectorAll("form[data-confirm]").forEach((form) => {
            form.addEventListener("submit", (e) => {
                e.preventDefault();
                pendingForm = form;
                if (modalText) {
                    modalText.textContent = form.getAttribute("data-confirm") || "Are you sure you want to proceed?";
                }
                modal.classList.add("open");
            });
        });

        modalCancel.addEventListener("click", () => {
            modal.classList.remove("open");
            pendingForm = null;
        });

        modalConfirm.addEventListener("click", () => {
            if (pendingForm) {
                const formToSubmit = pendingForm;
                pendingForm = null;
                modal.classList.remove("open");
                formToSubmit.submit();
            }
        });
    }

    // Scroll-reveal animations for cards and sections
    const revealTargets = document.querySelectorAll(".event-card, .feature-box, .stat-card, .card");
    if ("IntersectionObserver" in window && revealTargets.length > 0) {
        const observer = new IntersectionObserver(
            (entries) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) {
                        entry.target.classList.add("visible");
                        observer.unobserve(entry.target);
                    }
                });
            },
            { threshold: 0.08 }
        );
        revealTargets.forEach((el) => {
            el.classList.add("reveal");
            observer.observe(el);
        });
    }

    // Live search filter on /events/
    const eventSearch = document.getElementById("eventSearchInput");
    if (eventSearch) {
        const cards = document.querySelectorAll(".event-card[data-search]");
        eventSearch.addEventListener("input", () => {
            const q = eventSearch.value.trim().toLowerCase();
            cards.forEach((card) => {
                const hay = card.getAttribute("data-search").toLowerCase();
                card.style.display = hay.includes(q) ? "" : "none";
            });
        });
    }
});

