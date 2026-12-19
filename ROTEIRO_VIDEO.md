# Roteiro do vídeo (até 3 minutos)

**0:00 a 0:25. O problema**
"Na gestão de documentos, identificar a espécie documental é um dos primeiros passos do tratamento técnico. Este MVP sugere automaticamente a espécie de documentos legislativos a partir da ementa, usando dados abertos da Câmara de 2023." Mostrar o README.

**0:25 a 1:10. O notebook**
Rolar o Colab mostrando: carga pela URL, seleção das sete espécies, anonimização (antes e depois), holdout, pipelines, boxplot comparando os quatro algoritmos, tabela final com o SVM em primeiro (F1 em torno de 0,93) e a matriz de confusão. Comentar a confusão entre Parecer e Projeto de Lei.

**1:10 a 2:10. A aplicação funcionando**
1. Terminal: `python app.py`.
2. Abrir `front/index.html`.
3. Classificar três ementas:
   * "Solicita ao Ministro de Estado da Saúde informações sobre a compra de vacinas." → Requerimento de Informação
   * "Sugere ao Poder Executivo a criação de uma universidade federal no sul do Piauí." → Indicação
   * "Altera a Lei nº 8.069, de 13 de julho de 1990, para dispor sobre a proteção de crianças em ambiente digital." → Projeto de Lei
4. Mostrar o histórico e, rapidamente, o Swagger em `/openapi/swagger`.

**2:10 a 2:40. Teste automatizado**
Rodar `pytest -v` e mostrar os testes passando. Explicar os limites (acurácia e F1 de 0,90, revocação mínima de 0,70) e que um modelo ruim seria barrado.

**2:40 a 3:00. Segurança e fechamento**
"Os nomes de parlamentares são pseudonimizados no treino e na predição, e a API não guarda os textos recebidos. A ferramenta apoia o profissional de arquivo, sem substituir a análise arquivística."
