"""API do MVP: sugere a espécie documental a partir da ementa."""
import logging

from flask import redirect
from flask_cors import CORS
from flask_openapi3 import Info, OpenAPI, Tag

from model import ClassificadorEspecie
from schemas import (ClassificacaoEntradaSchema, ClassificacaoSaidaSchema,
                     EspeciesSchema, ErroSchema)

info = Info(title="API de Espécie Documental", version="1.0.0",
            description="Sugere a espécie documental de uma ementa legislativa.")
app = OpenAPI(__name__, info=info)
CORS(app)
logging.basicConfig(level=logging.INFO)

classificador = ClassificadorEspecie()

tag_documentacao = Tag(name="Documentação", description="Documentação da API (Swagger)")
tag_classificacao = Tag(name="Classificação", description="Predição da espécie documental")


@app.get("/", tags=[tag_documentacao])
def documentacao():
    """Redireciona para a documentação interativa da API."""
    return redirect("/openapi")


@app.get("/especies", tags=[tag_classificacao], responses={200: EspeciesSchema})
def listar_especies():
    """Lista as espécies documentais que o modelo reconhece."""
    return {"especies": classificador.especies}, 200


@app.post("/classificacao", tags=[tag_classificacao],
          responses={200: ClassificacaoSaidaSchema, 400: ErroSchema})
def classificar(body: ClassificacaoEntradaSchema):
    """Recebe uma ementa e devolve a espécie documental sugerida.

    O texto é anonimizado antes da predição e não é armazenado nem registrado em log.
    """
    ementa = body.ementa.strip()
    if not ementa:
        return {"mensagem": "Informe a ementa do documento."}, 400
    especie = classificador.prever(ementa)
    alternativas = classificador.ranking(ementa)
    app.logger.info("Classificação realizada: %s", especie)  # sem registrar o texto
    return {"especie": especie, "alternativas": alternativas}, 200


if __name__ == "__main__":
    app.run(debug=False)
