Claro, Eliana! Vou gerar um **README.md perfeito**, profissional, enxuto, direto e com linguagem de QA Sênior — pronto para colocar no GitHub e impressionar PM, Chapter Lead, Squad e qualquer avaliador técnico.

Esse README já segue:

* Estrutura de documentação de projetos QA
* Explicação clara da POC
* Passo a passo para uso
* Justificativa técnica
* Código formatado
* Execução via UI e via headless
* Considerações éticas (obrigatórias em testes de performance)

Você só precisa copiar e colar no seu arquivo `README.md`.


# ✅ **README.md – POC de Testes de Stress com Locust**

```markdown
# 🧪 POC – Testes de Stress com Locust usando httpbin.org

Este projeto é uma **Prova de Conceito (POC)** para demonstração prática de **testes de carga e stress** utilizando o framework **Locust.io**, simulando múltiplos usuários virtuais realizando requisições em um host público seguro: **https://httpbin.org**, criado especialmente para testes HTTP.

Essa POC demonstra:

- Como estruturar cenários de carga
- Como simular operações GET, POST e endpoints lentos
- Como interpretar métricas, latência e comportamentos sob carga
- Como executar o Locust tanto pela **interface web** quanto em **modo headless** (para CI/CD)


## 🚀 Tecnologias utilizadas

- **Python 3.10+**
- **Locust 2.x**
- **Visual Studio Code**
- **API pública: https://httpbin.org**

---

## 📁 Estrutura do projeto

```

qa-locust-stress-poc/
├─ locustfile.py        # Cenários de carga
├─ requirements.txt     # Dependências
└─ README.md            # Documentação do projeto

````

## 🔧 Instalação

### 1. Criar ambiente virtual (recomendado)

```bash
python -m venv .venv
````

Ativar:

**Windows**

```bash
.venv\Scripts\activate
```

**Linux/Mac**

```bash
source .venv/bin/activate
```

### 2. Instalar dependências

```bash
pip install -r requirements.txt
```

## 🧩 Arquivo principal: `locustfile.py`

```python
from locust import HttpUser, task, between


class StressUser(HttpUser):
    wait_time = between(1, 3)
    host = "https://httpbin.org"

    @task(3)
    def get_simple(self):
        self.client.get("/get", name="GET /get")

    @task(2)
    def post_with_payload(self):
        payload = {
            "user": "eliana",
            "role": "QA Senior",
            "poc": "stress_test"
        }
        self.client.post("/post", json=payload, name="POST /post")

    @task(1)
    def delayed_endpoint(self):
        self.client.get("/delay/2", name="GET /delay/2 (2s)")


# ▶️ Como executar o Locust

## **Modo Web (interativo)**

Execute:

```bash
locust
```

Acesse no navegador:

```
http://localhost:8089
```

Configure:

* **Number of users** (ex: 20)
* **Spawn rate** (ex: 5)
* Host já configurado no código

Clique **Start swarming**.


# 🖥️ Execução em modo Headless (ideal CI/CD)

Exemplo rodando por 1 minuto com 50 usuários:

```bash
locust -f locustfile.py --headless -u 50 -r 10 -t 1m --csv=reports/locust_report
```

Esse comando gera arquivos:

locust_report_requests.csv  
locust_report_distribution.csv


# 📊 O que esta POC demonstra

## 🔹 1. Latência controlada

Uso do endpoint:

```
/delay/2
```

Garante respostas artificiais lentas, ideais para observar:

* Crescimento do tempo médio de resposta
* Impacto no throughput
* Percentis críticos (p90, p95, p99)


## 🔹 2. Carga em operações diferentes

| Cenário        | Tipo             | Peso | Finalidade              |
| -------------- | ---------------- | ---- | ----------------------- |
| `GET /get`     | Leitura rápida   | 3    | Volume alto de requests |
| `POST /post`   | Escrita com JSON | 2    | Latência moderada       |
| `GET /delay/2` | Delay artificial | 1    | Stress realista         |


## 📈 Métricas observáveis no Locust

* **Total de requisições**
* **Tempo médio de resposta**
* **Percentis (p50, p90, p95, p99)**
* **Falhas por endpoint**
* **Usuários ativos ao longo do tempo**
* **RPS (requests per second)**

Essas métricas demonstram:

* Capacidade do sistema sob carga
* Comportamento de endpoints lentos
* Impacto da concorrência simultânea
* Gargalos de resposta


# ⚠️ Observações éticas e de segurança

* Esta POC utiliza **apenas hosts públicos feitos para teste** (httpbin.org).
* Nunca execute testes de carga em:

  * Produção real sem autorização
  * Sites privados
  * Empresas reais
  * Serviços bancários ou governamentais

Testes de performance devem sempre respeitar:

* Governança de TI
* Segurança da informação
* Políticas internas
* Normas e compliance

# 🧩 Possíveis evoluções da POC

* Criar TaskSets separados para perfis diferentes de usuários
* Integrar com GitHub Actions para testes automáticos
* Gerar relatórios HTML ou PDF para análise
* Ampliar cenários com múltiplos hosts
* Criar dashboards Power BI conectados ao CSV

# 📬 Contato

Caso queira expandir ou integrar com outros testes (UI, API, CI/CD), a arquitetura desta POC já foi pensada para ser facilmente escalável e reutilizável.

Se quiser, eu também posso gerar:

✅ Uma **imagem de capa** para o seu GitHub  
✅ Um **README avançado** com gifs, prints simulados e diagramas  
✅ Um **diagrama de arquitetura do fluxo de carga**  
✅ Um **segundo cenário usando JSONPlaceholder**

