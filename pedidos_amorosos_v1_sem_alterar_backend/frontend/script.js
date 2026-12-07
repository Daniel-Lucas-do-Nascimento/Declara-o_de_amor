// Para testes locais. Na hospedagem, substitua pela URL pública da API.
const API_URL = "http://127.0.0.1:5000";
const form = document.querySelector("#pedido-form");
const nome = document.querySelector("#nome");
const aviso = document.querySelector("#aviso");
const formulario = document.querySelector("#formulario");
const resultado = document.querySelector("#resultado");
const frase = document.querySelector("#frase");
const mensagem = document.querySelector("#mensagem");
const gerarBtn = document.querySelector("#gerar-btn");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  aviso.textContent = "";
  gerarBtn.disabled = true;
  gerarBtn.textContent = "Preparando...";
  try {
    const response = await fetch(`${API_URL}/api/casamento`, {
      method: "POST", headers: {"Content-Type": "application/json"},
      body: JSON.stringify({nome: nome.value.trim()})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.erro || "Não foi possível criar o pedido.");
    frase.textContent = data.frase;
    formulario.classList.add("oculto");
    resultado.classList.remove("oculto");
  } catch (error) {
    aviso.textContent = error.message.includes("Failed to fetch")
      ? "Não foi possível acessar a API. Confira se python api.py está em execução."
      : error.message;
  } finally {
    gerarBtn.disabled = false;
    gerarBtn.textContent = "Criar pedido ♥";
  }
});

async function enviarResposta(resposta) {
  mensagem.textContent = "Enviando resposta...";
  document.querySelectorAll(".botoes button").forEach(b => b.disabled = true);
  try {
    const response = await fetch(`${API_URL}/api/casamento/resposta`, {
      method: "POST", headers: {"Content-Type": "application/json"},
      body: JSON.stringify({resposta})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.erro || "Erro ao enviar resposta.");
    mensagem.textContent = data.mensagem;
  } catch (error) {
    mensagem.textContent = error.message.includes("Failed to fetch")
      ? "Não foi possível acessar a API. Confira se ela está em execução."
      : error.message;
  } finally {
    document.querySelectorAll(".botoes button").forEach(b => b.disabled = false);
  }
}
document.querySelector("#sim-btn").addEventListener("click", () => enviarResposta("sim"));
document.querySelector("#nao-btn").addEventListener("click", () => enviarResposta("nao"));
document.querySelector("#voltar-btn").addEventListener("click", () => {
  resultado.classList.add("oculto"); formulario.classList.remove("oculto");
  mensagem.textContent = ""; nome.focus();
});
