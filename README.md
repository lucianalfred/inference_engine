Objetivo: Implementar um sistema que lê textos (.txt), extrai fatos e regras (com spaCy), realiza inferência lógica por encadeamento para frente (forward chaining) com unificação de variáveis, guarda justificações das inferências para construir árvores de prova, provê consulta lógica com prova detalhada e exibe a prova em forma gráfica (árvore). O sistema é containerizado com Docker e acompanha um notebook demonstrativo.

Como usar (resumo):

Instale dependências: pip install -r requirements.txt (ou use o Docker).

Inicie Streamlit: streamlit run app.py.

Carregue um ficheiro .txt com sentenças (ex.: "Sócrates é um humano. Todo humano é mortal.").

O sistema extrai fatos e regras, popula a data/knowledge.json.

Faça consultas lógicas (ex: mortal(Socrates)) e veja o resultado + prova gráfica.