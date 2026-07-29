document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".star-btn").forEach(btn => {
        btn.addEventListener("click", async () => {
            const symbol = btn.dataset.symbol;
            const inWatchlist = btn.dataset.inwatchlist.toLowerCase() === "true";

            const method = inWatchlist ? "DELETE" : "POST";

            const response = await fetch(`/watchlist/${symbol}`, {
                method: method
            });

            if (response.ok) {
                if (inWatchlist) {
                    btn.classList.remove("filled");
                    btn.textContent = "☆";
                    btn.dataset.inwatchlist = "false";
                } else {
                    btn.classList.add("filled");
                    btn.textContent = "★";
                    btn.dataset.inwatchlist = "true";
                }
            }
        });
    });
});