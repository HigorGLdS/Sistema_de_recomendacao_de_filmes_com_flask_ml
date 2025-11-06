async function carregarFilmes() {
    try {
        const res = await fetch("http://127.0.0.1:5000/api/filmes");
        if (!res.ok) throw new Error("Erro ao carregar filmes");

        const data = await res.json();
        const select = document.getElementById("filmeSelect");
        select.innerHTML = "";

        data.filmes.forEach(f => {
            const opt = document.createElement("option");
            opt.textContent = f;
            opt.value = f;
            select.appendChild(opt);
        });
    } catch (err) {
        console.error(err);
    }
}

document.getElementById("btnRecomendar").addEventListener("click", async () => {
    const filme = document.getElementById("filmeSelect").value;
    const lista = document.getElementById("listaRecomendacoes");
    lista.innerHTML = "<li>Buscando recomendações...</li>";

    try {
        const res = await fetch("http://127.0.0.1:5000/api/recomendar", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({ Filme: filme })
        });

        if (!res.ok) throw new Error("Erro ao buscar recomendações");

        const data = await res.json();
        lista.innerHTML = "";

        data.recomendacoes.forEach(r => {
            const li = document.createElement("li");
            li.textContent = r;
            lista.appendChild(li);
        });

    } catch (err) {
        lista.innerHTML = `<li>Erro: ${err.message}</li>`;
        console.error(err);
    }
});

carregarFilmes();