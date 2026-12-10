# Atividade - Panda

Dashboard feita em Python usando **Pandas** e **Streamlit** para a disciplina de Exploração Digital e Fundamentos Tecnológicos.

## Sobre o arquivo CSV
O anexo `datasets` postado na atividade estava vazio (`0 KB`), então utilizei uma base de dados CSV de exemplo gerada com ajuda de IA (`datasets/vendas_tecnologia.csv`) para conseguir ler os dados, aplicar filtros e montar os gráficos no Streamlit.

## Arquivos do projeto
- `app.py`: código principal da dashboard
- `datasets/vendas_tecnologia.csv`: base de dados utilizada
- `requirements.txt`: bibliotecas necessárias (`pandas` e `streamlit`)

## Como rodar
```bash
pip install -r requirements.txt
streamlit run app.py
```
