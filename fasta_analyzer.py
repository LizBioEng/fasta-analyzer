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
