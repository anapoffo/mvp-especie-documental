# MVP: Identificador de Espécie Documental

MVP da sprint **Engenharia de Sistemas de Software Inteligentes** (Pós-graduação PUC-Rio).

O sistema sugere a **espécie documental** de um documento legislativo (Projeto de Lei, Requerimento, Ofício, Parecer etc.) a partir da sua **ementa**. Em gestão de documentos, identificar a espécie é um passo da análise tipológica e apoia o protocolo, a aplicação do plano de classificação funcional e da tabela de temporalidade.

> A classificação **não** é feita por assunto, critério que a arquivologia não recomenda: o modelo reconhece um atributo formal e diplomático do documento.

## Estrutura do repositório

```
├── notebook/
│   └── MVP_especie_documental.ipynb   # criação do modelo (Google Colab)
├── data/
│   └── amostra_especies_2023.csv      # amostra de reserva dos dados da Câmara
├── api/                               # back-end Flask com o modelo embarcado
│   ├── app.py
│   ├── model/
│   │   ├── modelo_especie_documental.pkl   # pipeline exportado pelo notebook
│   │   ├── teste_especie_documental.csv    # conjunto de teste exportado pelo notebook
│   │   ├── classificador.py   # carga do modelo e predição
│   │   ├── anonimizador.py    # pseudonimização de nomes e partidos
│   │   ├── avaliador.py       # métricas de desempenho
│   │   └── requisitos.py      # limites mínimos para implantação
│   ├── schemas/               # validação de entrada e saída (Pydantic)
│   ├── tests/                 # testes PyTest
│   └── requirements.txt
└── front/                     # front-end em HTML, CSS e JavaScript
```

## Dados

Proposições apresentadas na Câmara dos Deputados em 2023, do [portal de Dados Abertos da Câmara](https://dadosabertos.camara.leg.br/swagger/api.html#staticfile). O notebook lê o CSV direto da URL oficial e, se ela estiver fora do ar, usa a amostra em `data/` pela URL "raw" do GitHub.

Espécies reconhecidas: Projeto de Lei, Projeto de Decreto Legislativo, Requerimento, Requerimento de Informação, Indicação, Ofício e Parecer.

## Notebook

Abra `notebook/MVP_especie_documental.ipynb` no Google Colab e execute todas as células (leva cerca de 2 a 4 minutos). No fim, o notebook baixa dois arquivos: `modelo_especie_documental.pkl` e `teste_especie_documental.csv`. Copie os dois para `api/model/`.

## Como executar a API

Requer Python 3.10 a 3.13 (o scikit-learn 1.6.1, mesma versão do Colab, não tem suporte ao Python 3.14).

```bash
cd api
python -m venv .venv
# Windows: .venv\Scripts\activate    |    Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

A API sobe em `http://127.0.0.1:5000`. A documentação interativa (Swagger) fica em `http://127.0.0.1:5000/openapi/swagger`.

| Método | Rota | Descrição |
|---|---|---|
| POST | `/classificacao` | Recebe `{"ementa": "..."}` e devolve a espécie sugerida e as alternativas |
| GET | `/especies` | Lista as espécies que o modelo reconhece |

> A versão do `scikit-learn` no `requirements.txt` deve ser a mesma do Colab (o notebook imprime essa versão na primeira célula). Se for diferente, ajuste o `requirements.txt` antes de instalar.

## Como executar o front-end

Com a API rodando, abra o arquivo `front/index.html` no navegador. Digite ou cole uma ementa e clique em **Identificar espécie**.

## Testes automatizados

```bash
cd api
pytest -v
```

Os testes de `tests/test_modelo.py` carregam o modelo embarcado e o avaliam no conjunto de teste exportado pelo notebook. O modelo só passa se atender aos requisitos definidos em `model/requisitos.py`:

| Métrica | Limite mínimo | Por quê |
|---|---|---|
| Acurácia | 0,90 | O modelo escolhido ficou em torno de 0,93; a margem tolera pequenas variações entre execuções. |
| F1 macro | 0,90 | Dá o mesmo peso a todas as espécies, inclusive às que têm menos exemplos. |
| Menor revocação entre as espécies | 0,70 | Garante que nenhuma espécie seja praticamente ignorada (a mais difícil, Parecer, fica em torno de 0,75). |

Se o arquivo do modelo for trocado por um que não atinja esses limites, os testes falham e a implantação deve ser bloqueada. Há também um teste que prova isso com um modelo ingênuo, que sempre chuta a espécie mais comum. Os testes de `tests/test_api.py` verificam a rota de classificação e a anonimização.

## Desenvolvimento de software seguro: reflexão

Mesmo usando dados públicos, o projeto aplica boas práticas de proteção de dados:

* **Minimização (LGPD, art. 6º, III):** o modelo usa só a ementa e a espécie. As demais colunas do arquivo da Câmara (autores, relatores, órgãos, links) não são lidas.
* **Pseudonimização:** nomes de parlamentares (precedidos de "Dep.", "Deputado(a)", "Senador(a)", "Relator(a)") e o padrão `(PARTIDO-UF)` são trocados por `[NOME]` e `[PARTIDO-UF]`, no treino e em cada predição. Além de proteger dados pessoais, isso evita que o modelo associe espécies a pessoas.
* **Nada é armazenado:** a API não guarda as ementas recebidas e o log registra apenas a espécie prevista, nunca o texto. O histórico do front-end fica só na memória da página.
* **Validação de entrada:** o Pydantic exige ementas entre 10 e 3.000 caracteres, e o front-end exibe o texto com `textContent`, o que evita injeção de HTML (XSS).
* **Limitações e próximos passos:** a pseudonimização por expressões regulares não pega todos os casos (por exemplo, nomes de ministros citados no meio da ementa). Em documentos de um órgão real, com dados de cidadãos (nomes, CPF, endereços), seria preciso usar reconhecimento de entidades nomeadas, mascarar documentos de identificação, controlar o acesso à API com autenticação e restringir o CORS ao domínio do front-end.

## Vídeo

Roteiro sugerido em `ROTEIRO_VIDEO.md` (máximo de 3 minutos).
