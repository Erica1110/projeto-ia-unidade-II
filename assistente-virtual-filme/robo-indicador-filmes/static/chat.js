const chatMessages = document.getElementById("chat-messages");
const inputMensagem = document.getElementById("input-mensagem");
const btnEnviar = document.getElementById("btn-enviar");

function adicionarMensagem(texto, tipo) {
    const mensagem = document.createElement("div");
    mensagem.classList.add("mensagem", `mensagem-${tipo}`);
    mensagem.textContent = texto;
    chatMessages.appendChild(mensagem);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

async function enviarMensagem() {
    const texto = inputMensagem.value.trim();
    console.log("Tentando enviar:", texto);

    if (!texto) {
        console.log("Mensagem vazia, abortando.");
        return;
    }

    adicionarMensagem(texto, "usuario");
    inputMensagem.value = "";

    try {
        console.log("Fazendo requisição para /perguntar...");
        const resposta = await fetch("/perguntar", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ mensagem: texto })
        });

        console.log("Status da resposta:", resposta.status);
        const dados = await resposta.json();
        console.log("Resposta recebida:", dados);
        adicionarMensagem(dados.resposta, "robo");
    } catch (erro) {
        console.error("Erro ao enviar:", erro);
        adicionarMensagem("Erro ao conectar com o servidor.", "robo");
    }
}

btnEnviar.addEventListener("click", () => {
    console.log("Botão clicado!");
    enviarMensagem();
});

inputMensagem.addEventListener("keydown", (evento) => {
    if (evento.key === "Enter") {
        console.log("Enter pressionado!");
        enviarMensagem();
    }
});

window.addEventListener("load", () => {
    console.log("Chat carregado!");
    adicionarMensagem("Olá! Sou o CineBot 🎬 Posso te recomendar filmes por gênero e responder suas dúvidas sobre cinema. Como posso te ajudar?", "robo");
});