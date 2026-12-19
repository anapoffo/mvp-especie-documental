const URL_API = 'http://127.0.0.1:5000';

const campoEmenta = document.getElementById('ementa');
const botaoClassificar = document.getElementById('botao-classificar');
const botaoLimpar = document.getElementById('botao-limpar');
const secaoResultado = document.getElementById('resultado');
const textoEspecie = document.getElementById('especie');
const listaAlternativas = document.getElementById('alternativas');
const corpoHistorico = document.getElementById('historico');

function resumir(texto, limite = 90) {
  return texto.length > limite ? `${texto.slice(0, limite)}…` : texto;
}

function mostrarResultado(dados) {
  textoEspecie.textContent = dados.especie;
  textoEspecie.classList.remove('erro');
  listaAlternativas.innerHTML = '';
  dados.alternativas.forEach((especie) => {
    const item = document.createElement('li');
    item.textContent = especie;
    listaAlternativas.appendChild(item);
  });
  secaoResultado.classList.remove('oculto');
}

function mostrarErro(mensagem) {
  textoEspecie.textContent = mensagem;
  textoEspecie.classList.add('erro');
  listaAlternativas.innerHTML = '';
  secaoResultado.classList.remove('oculto');
}

function adicionarAoHistorico(ementa, especie) {
  const linha = document.createElement('tr');
  const celulaEmenta = document.createElement('td');
  const celulaEspecie = document.createElement('td');
  celulaEmenta.textContent = resumir(ementa);
  celulaEspecie.textContent = especie;
  linha.append(celulaEmenta, celulaEspecie);
  corpoHistorico.prepend(linha);
}

async function classificar() {
  const ementa = campoEmenta.value.trim();
  if (ementa.length < 10) {
    mostrarErro('Digite uma ementa com pelo menos 10 caracteres.');
    return;
  }
  botaoClassificar.disabled = true;
  try {
    const resposta = await fetch(`${URL_API}/classificacao`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ ementa }),
    });
    if (!resposta.ok) throw new Error(`Erro ${resposta.status}`);
    const dados = await resposta.json();
    mostrarResultado(dados);
    adicionarAoHistorico(ementa, dados.especie);
  } catch (erro) {
    mostrarErro('Não foi possível consultar a API. Verifique se o back-end está rodando.');
  } finally {
    botaoClassificar.disabled = false;
  }
}

async function carregarEspecies() {
  try {
    const resposta = await fetch(`${URL_API}/especies`);
    const dados = await resposta.json();
    const lista = document.getElementById('lista-especies');
    dados.especies.forEach((especie) => {
      const item = document.createElement('li');
      item.textContent = especie;
      lista.appendChild(item);
    });
  } catch (erro) {
    console.error('Falha ao carregar as espécies', erro);
  }
}

botaoClassificar.addEventListener('click', classificar);
botaoLimpar.addEventListener('click', () => {
  campoEmenta.value = '';
  secaoResultado.classList.add('oculto');
  campoEmenta.focus();
});
carregarEspecies();
