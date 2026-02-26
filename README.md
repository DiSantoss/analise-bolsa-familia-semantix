# 📊 Análise de Investimento Social: Bolsa Família 2021
### 🤝 Projeto Integrador | Parceria EBAC & Semantix

![Semantix Banner](https://img.shields.io/badge/Partner-Semantix-blue?style=for-the-badge&logo=databricks&logoColor=white&color=0E1133)
![Status](https://img.shields.io/badge/Status-Finalizado-success?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Looker](https://img.shields.io/badge/Looker_Studio-4285F4?style=for-the-badge&logo=googlecloud&logoColor=white)

---

## 🔹 1. Dissertação sobre o Problema

### 🎯 O Desafio
O Brasil possui dimensões continentais e desigualdades profundas. Monitorar a distribuição de renda não é apenas uma tarefa estatística, mas uma necessidade social para garantir que o auxílio chegue às cidades mais vulneráveis.

### 📈 Relevância Social
Em 2021, o monitoramento dos repasses foi vital para a sobrevivência de milhões de famílias. Este projeto foca em entender a **eficiência dessa distribuição**, cruzando dados de pagamento com o porte populacional dos municípios.

### 💡 A Solução via Dados
Utilizando **Big Data**, transformamos milhões de registros brutos em indicadores claros de **Investimento Per Capita**, permitindo identificar onde o programa é o principal motor da economia local.

---

## 🔹 2. Fontes de Dados
| Fonte | Tipo | Descrição |
| :--- | :--- | :--- |
| **Portal da Transparência** | CSV | Dados de pagamentos mensais (Jan/Jun/Nov 2021) |
| **IBGE** | XLS | Estimativas populacionais 2021 |
| **MDS/Governo** | CSV | Malha geográfica e Porte dos Municípios |

---

## 🔹 3. Pipeline de Dados (ETL)

Utilizamos **Python** para processar o volume massivo de dados:
* ✅ **Otimização:** Leitura em *Chunks* para arquivos de grande escala.
* ✅ **Sanitização:** Normalização de strings para cruzamento perfeito de bases.
* ✅ **Modelagem:** Criação de métricas customizadas como o *Gasto Per Capita*.

---

## 🔹 4. 🧠 Relatório de Insights
> **Insight Principal:** Cidades de **Pequeno Porte I e II** recebem proporcionalmente mais recursos por habitante do que as Metrópoles, confirmando a função redistributiva do programa.

* 📍 **Regionalismo:** Norte e Nordeste apresentam os maiores índices de cobertura.
* 📅 **Estabilidade:** Fluxo de caixa constante nos períodos analisados de 2021.

---

## 🔹 5. Visualização (Dashboard Interativo)

O Dashboard foi construído no **Looker Studio**, priorizando a experiência do usuário e a clareza visual seguindo a identidade visual do projeto.

🚀 **[CLIQUE AQUI PARA ACESSAR O DASHBOARD INTERATIVO](https://lookerstudio.google.com/reporting/961784d0-5c71-4e5b-a5a6-fa90d4b9067b)**

<img width="901" height="677" alt="dashboard" src="https://github.com/user-attachments/assets/343647a4-eaf5-4842-9af0-08efc342544d" />

---

## 🔹 6. Declaração de Autorização

> Eu, **Diego leandro dos Santos**, portador(a) da Cédula de Identidade RG nº **33.116.375-8**, inscrito no CPF sob nº **482.764.038-67**, autorizo a cessão do meu projeto em favor da Semantix, bem como a divulgação do meu nome como autor responsável pelo projeto, uma vez que será possível incluir esse trabalho em meu portfólio de trabalho. Nesse sentido, autorizo também a divulgação dos meus contatos telefone e e-mail para a Semantix, tão somente para uso interno com finalidade única de contato em decorrência da elaboração do projeto mencionado.

---

## 📩 Contato
- **Nome:** Diego Santos
- **LinkedIn:** https://www.linkedin.com/in/dados-disantos/
- **Email:** d.96leandro@gmail.com
