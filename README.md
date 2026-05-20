# FASTA Analyzer

Vamos começar a manipular o seu arquivo FASTA no Linux? 🧬

O FASTA Analyzer é um mini projeto em Python criado para iniciantes em bioinformática.  
Com ele, você pode analisar arquivos FASTA diretamente pelo terminal Linux/macOS e gerar 
automaticamente um relatório `.txt` com os resultados.

---

# Funcionalidades

O programa realiza automaticamente:

- Leitura de arquivos FASTA
- Remoção de cabeçalhos (`>`)
- Contagem total de bases
- Quantidade de:
  - Adenina (A)
  - Timina (T)
  - Citosina (C)
  - Guanina (G)
- Cálculo de GC Content (%GC)
- Geração automática de relatório `.txt`

---

# Estrutura do projeto

```text
fasta-analyzer/
├── fastas/
│   └── zika.fasta
├── results/
│   └── zika.txt
├── fasta_analyzer.py
├── README.md
└── .gitignore
```

---

# Pré-requisitos

Você precisa ter:

- Python 3 instalado
- Terminal Linux/macOS
- Um arquivo FASTA

---

# Criando a pasta do projeto

No terminal:

```bash
mkdir - p fasta-analyzer/{fasta,results}
cd fasta-analyzer
```

---

# Adicionando o arquivo FASTA

Coloque o seu arquivo `.fasta` dentro da pasta:

```text
fastas/
```

Exemplo:

```text
fastas/zika.fasta
```

---

# Criando o programa Python

Dentro da pasta do projeto:

```bash
nano fasta_analyzer.py
```

Depois, copie e cole o código abaixo dentro do arquivo:

```python
import sys

arquivo_fasta = sys.argv[1]

sequencia = ""

with open(arquivo_fasta) as arquivo:
    for linha in arquivo:
        if not linha.startswith(">"):
            sequencia += linha.strip()

total_bases = len(sequencia)

a = sequencia.count("A")
t = sequencia.count("T")
c = sequencia.count("C")
g = sequencia.count("G")

gc = g + c
gc_content = (gc / total_bases) * 100

nome_saida = "results/" + arquivo_fasta.split("/")[-1].replace(".fasta", ".txt")

with open(nome_saida, "w") as relatorio:

    relatorio.write("====================================\n")
    relatorio.write("FASTA ANALYZER\n")
    relatorio.write("====================================\n\n")

    relatorio.write(f"Arquivo analisado: {arquivo_fasta}\n\n")

    relatorio.write(f"Total de bases: {total_bases}\n\n")

    relatorio.write("Quantidade de nucleotídeos:\n\n")

    relatorio.write(f"A: {a}\n")
    relatorio.write(f"T: {t}\n")
    relatorio.write(f"C: {c}\n")
    relatorio.write(f"G: {g}\n\n")

    relatorio.write(f"GC Content: {gc_content:.2f}%\n\n")

    relatorio.write("Análise concluída com sucesso.\n")

print(f"Relatório salvo em: {nome_saida}")
```

---

# Salvando o arquivo no nano

Após colar o código:

```text
CTRL + O
```

Pressione ENTER para salvar.

Depois:

```text
CTRL + X
```

para sair do nano.

---

# Executando o programa

No terminal:

```bash
python3 fasta_analyzer.py fastas/zika.fasta
```

Você também pode analisar qualquer outro FASTA:

```bash
python3 fasta_analyzer.py fastas/dengue.fasta
```

---

# Resultado gerado

O programa cria automaticamente um relatório `.txt` dentro da pasta:

```text
results/
```

Exemplo:

```text
results/zika.txt
```

---

# Exemplo de saída

```text
====================================
FASTA ANALYZER
====================================

Arquivo analisado: fastas/zika.fasta

Total de bases: 10808

Quantidade de nucleotídeos:

A: 2956
T: 2312
C: 2383
G: 3157

GC Content: 51.26%

Análise concluída com sucesso.
```

---

# O que foi praticado neste projeto

- Python básico
- Manipulação de arquivos
- Linux terminal
- Bioinformática
- Leitura de FASTA
- Contagem de nucleotídeos
- GC Content
- Escrita de arquivos `.txt`
- Argumentos de linha de comando (`sys.argv`)

---

# Próximos passos

Ideias futuras:

- Exportar CSV
- Validar sequências
- Identificar caracteres inválidos
- Gerar gráficos
- Usar Biopython
- Ler múltiplos FASTA
- Interface web com Streamlit

---

# Autor

Projeto desenvolvido durante os estudos iniciais em Bioinformática 🧬
