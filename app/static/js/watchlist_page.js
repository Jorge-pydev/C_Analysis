document.addEventListener("DOMContentLoaded", () => {
    const container = document.getElementById("watchlist-container");

    container.addEventListener("click", async (e) => {
        const btn = e.target.closest(".delete-btn");
        if (!btn) return;

        const symbol = btn.dataset.symbol;
        const card = document.getElementById(`card-${symbol}`);

        try {
            const res = await fetch(`/watchlist/${symbol}`, {
                method: "DELETE",
                headers: { "X-Requested-With": "XMLHttpRequest" }
            });

            if (!res.ok) {
                console.error("Error al eliminar", await res.text());
                return;
            }

            // Animación fade-out
            card.classList.add("fade-out");

            setTimeout(() => {
                card.remove();
            }, 300);

        } catch (err) {
            console.error("Error en la petición:", err);
        }
    });
});