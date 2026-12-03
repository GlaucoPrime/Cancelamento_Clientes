# 📊 Análise de Cancelamento de Clientes | Python & Streamlit

Projeto de análise exploratória de dados desenvolvido em Python, com o objetivo de identificar padrões associados ao cancelamento de clientes (*Customer Churn*) e investigar possíveis estratégias para reduzir a perda de assinantes.

A análise foi transformada em um dashboard interativo utilizando Streamlit, permitindo visualizar indicadores, explorar diferentes variáveis e simular cenários de retenção de clientes.

## 🚀 Acesse o projeto

**🌐 Aplicação interativa:** [Cancelamento de Clientes — Streamlit](https://cancelamentoclientes1.streamlit.app)

**💻 Código-fonte:** [GitHub — Cancelamento_Clientes](https://github.com/GlaucoPrime/Cancelamento_Clientes)

Experimente o dashboard diretamente pelo navegador, sem precisar instalar Python ou configurar um ambiente local.

## 📌 Sobre o desafio

O projeto parte de um cenário empresarial em que uma empresa com uma grande carteira de clientes percebeu que uma parcela significativa de seus consumidores havia cancelado os serviços.

O desafio consiste em investigar os dados disponíveis para compreender quais características e comportamentos estão associados aos cancelamentos, identificando oportunidades de melhoria nos processos de atendimento, cobrança e contratação.

A proposta foi utilizar Python para explorar a base de dados, interpretar os resultados e transformar as descobertas em uma ferramenta visual e interativa.

## 📂 Base de dados

A análise utiliza uma base com **50.000 registros de clientes**, contendo informações relacionadas ao perfil, utilização dos serviços e histórico de relacionamento com a empresa.

Entre as variáveis analisadas estão:

- Idade e sexo;
- Tempo como cliente;
- Frequência de utilização;
- Quantidade de ligações para o call center;
- Dias de atraso nos pagamentos;
- Tipo de assinatura;
- Duração do contrato;
- Total gasto;
- Meses desde a última interação;
- Situação do cancelamento.

Durante o tratamento dos dados, foram removidos identificadores sem relevância para a análise e registros com valores ausentes, resultando em 49.996 registros utilizados na exploração.

## 🔎 Principais resultados

Na análise inicial, foram identificados os seguintes indicadores:

| Indicador | Resultado |
|---|---:|
| Registros analisados | 49.996 |
| Clientes que cancelaram | 28.393 |
| Clientes que não cancelaram | 21.603 |
| Taxa de cancelamento | 56,79% |
| Taxa de permanência | 43,21% |

### Fatores associados ao cancelamento

A exploração dos dados destacou três situações importantes:

**1. Ligações para o call center**

Clientes que realizaram mais de quatro ligações apresentaram uma associação relevante com o cancelamento.

Possível ação: estabelecer alertas para acompanhamento de clientes que entram em contato repetidamente com o suporte.

**2. Duração do contrato**

Os contratos mensais apresentaram uma associação relevante com o cancelamento.

Possível ação: investigar estratégias de incentivo à contratação de planos trimestrais e anuais.

**3. Atrasos nos pagamentos**

Clientes com mais de 20 dias de atraso apresentaram uma associação relevante com o cancelamento.

Possível ação: desenvolver alertas preventivos para a equipe de cobrança e acompanhamento antecipado dos clientes inadimplentes.

Essas observações representam padrões encontrados na base analisada e não comprovam, isoladamente, uma relação de causa e efeito.

## 🧪 Simulação de cenários

Após identificar os fatores associados ao cancelamento, foi realizada uma simulação aplicando três filtros à base original:

- Clientes com até quatro ligações para o call center;
- Clientes com até 20 dias de atraso;
- Exclusão dos contratos mensais.

Com a aplicação conjunta desses critérios, a proporção de clientes sem cancelamento entre os registros restantes chegou a aproximadamente **81,65%**.

A simulação permite observar como a composição da base muda quando determinados critérios são aplicados.

É importante destacar que esse resultado não representa uma previsão de retenção nem comprova que as medidas propostas evitariam os cancelamentos na prática.

## 🖥️ Dashboard interativo

A análise foi transformada em uma aplicação web utilizando Streamlit, dividida em três áreas principais:

### 📌 Visão geral
Apresenta os principais indicadores da base, a quantidade de clientes que cancelaram e a distribuição entre clientes ativos e cancelados.

### 🔎 Exploração dos dados
Permite selecionar diferentes variáveis e visualizar gráficos comparativos, facilitando a investigação dos padrões associados ao cancelamento.

### 🧪 Simulação de melhorias
Disponibiliza filtros interativos para aplicar os critérios identificados na análise original e comparar os resultados com a base completa.

A aplicação também conta com alternância entre modo claro e modo noturno.

**[🚀 Acesse o dashboard e explore os resultados](https://cancelamentoclientes1.streamlit.app)**

## 🛠️ Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| Python | Desenvolvimento da análise e aplicação |
| Pandas | Manipulação, limpeza e exploração dos dados |
| Plotly Express | Construção de gráficos interativos |
| Streamlit | Desenvolvimento do dashboard web |

## ⚙️ Como executar localmente

### 1. Clone o repositório

```bash
git clone https://github.com/GlaucoPrime/Cancelamento_Clientes.git
```

### 2. Entre na pasta do projeto

```bash
cd Cancelamento_Clientes
```

### 3. Crie um ambiente virtual

```bash
python -m venv venv
```

### 4. Ative o ambiente virtual

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### 5. Instale as dependências

```bash
pip install -r requirements.txt
```

### 6. Execute o dashboard

```bash
streamlit run app.py
```

A aplicação estará disponível em:

```text
http://localhost:8501
```

**Importante:** para executar localmente, mantenha o arquivo `cancelamentos_sample.csv` no diretório raiz do projeto ou dentro da pasta `Python Insights`, conforme a estrutura de carregamento configurada no código.

## 📁 Estrutura do projeto

```text
Cancelamento_Clientes/
│
├── Python Insights/
│   ├── inicial.ipynb
│   └── cancelamentos_sample.csv
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .python-version
└── README.md
```

*A estrutura acima representa a organização esperada da aplicação. Os nomes dos arquivos devem corresponder aos existentes no repositório.*

## 🎯 Aprendizados e objetivos técnicos

Com este projeto, foram explorados conhecimentos relacionados a:

- Importação, limpeza e tratamento de dados;
- Análise exploratória de dados (EDA);
- Identificação e interpretação de padrões;
- Construção de gráficos para análise comparativa;
- Manipulação de DataFrames com Pandas;
- Desenvolvimento de dashboards interativos com Streamlit;
- Simulação de cenários utilizando filtros sobre uma base de dados.

## 👨‍💻 Desenvolvedor

**Glauco Vinícius Barbosa Telino**

Estudante de Análise e Desenvolvimento de Sistemas no IFPE Campus Recife, interessado em desenvolvimento de software, análise de dados e construção de soluções tecnológicas.

- [LinkedIn](https://linkedin.com/in/glauco-telino)
- [GitHub](https://github.com/GlaucoPrime)

---

*Projeto desenvolvido com Python, Pandas, Plotly e Streamlit.*
