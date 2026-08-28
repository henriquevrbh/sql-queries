# DADOS DO ALUNO
NOME_ALUNO = "Henrique do Vale Ribeiro"

# =============================================================================
# CÓDIGO DE PREPARAÇÃO DO AMBIENTE (NÃO ALTERAR)
# =============================================================================
import sqlite3
import pandas as pd

def salvar_consulta(query, filename):
    """Função auxiliar para executar a consulta e salvar o resultado em um arquivo de texto.
    Se a consulta estiver em branco (não preenchida), gera um arquivo de saída vazio."""

    # Verifica se a consulta foi preenchida. Remove comentários SQL (linhas com --),
    # espaços em branco e quebras de linha para checar se há de fato algum código SQL.
    linhas_sql = [
        linha.strip() for linha in query.split('\n')
        if linha.strip() and not linha.strip().startswith('--')
    ]
    if not linhas_sql:
        # Consulta em branco: gera arquivo vazio
        open(filename, 'w').close()
        print(f"Consulta para '{filename}' está em branco. Arquivo vazio gerado.")
        return

    try:
        # Conexão com o banco de dados
        con = sqlite3.connect('database.db')

        df = pd.read_sql_query(query, con)
        df.to_csv(filename, sep='|', index=False)
        print(f"Resultado para '{filename}' salvo com sucesso.")
        con.close()
    except Exception as e:
        # Garante que a conexão seja fechada mesmo em caso de erro
        if 'con' in locals() and con:
            con.close()
        # Em caso de erro, ainda gera um arquivo vazio para não interromper o fluxo
        open(filename, 'w').close()
        print(f"Ocorreu um erro na consulta para '{filename}': {e}")
        print(f"Arquivo vazio gerado para '{filename}'.")


# =============================================================================
# EXEMPLO DE PREENCHIMENTO 
# =============================================================================
# A consulta abaixo serve apenas como exemplo de como preencher as variáveis de
# consulta. Ela não faz parte da avaliação. Note que o SQL é escrito entre as
# aspas triplas (""" ... """) e pode ocupar várias linhas.
#
# Pergunta de exemplo: Liste o nome e o estado dos 5 primeiros municípios
# cadastrados, em ordem alfabética por nome.
query_exemplo = """
SELECT nome, estado
FROM municipios
ORDER BY nome
LIMIT 5;
"""

# =============================================================================
# Consultas baseadas em Álgebra Relacional
# =============================================================================

# A1
query_a1 = """
SELECT CD_DESCRICAO
FROM cid10
WHERE CID = 'A15'
"""

# A2
query_a2 = """
SELECT  latitude, longitude
FROM municipios
WHERE nome = 'Porto Alegre'
"""

# A3
query_a3 = """
SELECT  NOME_PROC
FROM procedimentos
WHERE PROC_REA = '101010010'
"""

# A4
query_a4 = """
SELECT N_AIH, CD_DESCRICAO
FROM internacoes, cid10
WHERE CNES = '2234416' AND DIAG_PRINC = CID
"""

# A5
query_a5 = """
SELECT nome, populacao
FROM municipios, dado_ibge
WHERE estado = 'RS' AND codigo_ibge = codigo_municipio_completo
"""

# =============================================================================
# Consultas baseadas em Linguagem Natural
# =============================================================================

# B1. Quantas internações foram registradas no total?
query_b1 = """
SELECT Count(*)
FROM internacoes
"""

# B2. Qual a idade média dos pacientes internados?
query_b2 = """
SELECT Avg(IDADE)
FROM internacoes
"""

# B3. Quantos municípios estão no estado do RS?
query_b3 = """
SELECT Count(*)
FROM municipios
WHERE estado = 'RS'
"""

# B4. Quantos casos de VDRL positivo foram registrados?
query_b4 = """
SELECT Count(*)
FROM condicoes_especificas
WHERE IND_VDRL = '1'
"""

# B5. Quantas internações duraram mais de 30 dias?
query_b5 = """
SELECT Count(*)
FROM internacoes
WHERE QT_DIARIAS > 30
"""

# B6. Qual a natureza, gestão e natureza jurídica do hospital com CNES '2234416'?
query_b6 = """
SELECT NATUREZA, GESTAO, NAT_JUR
FROM hospital
WHERE CNES = '2234416'
"""

# B7. Qual município tem a maior população segundo os dados do IBGE?
query_b7 = """
SELECT nome_municipio
FROM dado_ibge
WHERE populacao IN (SELECT Max(populacao) FROM dado_ibge)
"""

# B8. Qual o diagnóstico mais comum nas internações?
query_b8 = """
SELECT c.CD_DESCRICAO, COUNT(*)
FROM internacoes i
JOIN cid10 c ON i.DIAG_PRINC = c.CID
GROUP BY i.DIAG_PRINC
ORDER BY COUNT(*) DESC
LIMIT 1
"""

# B9. Quantas internações resultaram em óbito?
query_b9 = """
SELECT COUNT(N_AIH)
FROM mortes
"""

# B10. Quais as 10 principais causas de morte (com descrição)?
query_b10 = """
SELECT CID_MORTE, CD_DESCRICAO, Count(CID_MORTE)
FROM mortes, cid10
WHERE CID_MORTE = CID
GROUP BY CID_MORTE
ORDER BY Count(CID_MORTE) DESC
LIMIT 10
"""

# =============================================================================
# Consultas baseadas em Linguagem Natural - Desafios 
# =============================================================================

# C1. Quantos hospitais ficam em municípios com mais de 100 mil habitantes?
query_c1 = """
SELECT Count(DISTINCT h.CNES)
FROM hospital AS h, dado_ibge, internacoes AS i, municipios
WHERE h.CNES = i.CNES AND MUNIC_RES = codigo_6d AND codigo_municipio_completo = codigo_ibge AND populacao > 100
"""

# C2. Quais hospitais tiveram mais de 1000 internações registradas?
query_c2 = """
SELECT h.CNES, COUNT(*)
FROM hospital AS h, internacoes AS i
WHERE h.CNES = i.CNES
GROUP BY h.CNES
HAVING COUNT(*) > 1000
"""

# C3. Quais são as três causas de morte mais frequentes entre mulheres?
query_c3 = """
SELECT m.CID_MORTE, c.CD_DESCRICAO, COUNT(*)
FROM internacoes i, mortes m, cid10 c
WHERE i.N_AIH = m.N_AIH AND m.CID_MORTE = c.CID AND i.SEXO = 3
GROUP BY m.CID_MORTE
ORDER BY COUNT(*) DESC
LIMIT 3
"""


# =============================================================================
# EXECUÇÃO E SALVAMENTO
# =============================================================================
print("\nIniciando a execução e salvamento das consultas...")
salvar_consulta(query_exemplo, "output_exemplo.txt")
salvar_consulta(query_a1, "output_A1.txt")
salvar_consulta(query_a2, "output_A2.txt")
salvar_consulta(query_a3, "output_A3.txt")
salvar_consulta(query_a4, "output_A4.txt")
salvar_consulta(query_a5, "output_A5.txt")
salvar_consulta(query_b1, "output_B1.txt")
salvar_consulta(query_b2, "output_B2.txt")
salvar_consulta(query_b3, "output_B3.txt")
salvar_consulta(query_b4, "output_B4.txt")
salvar_consulta(query_b5, "output_B5.txt")
salvar_consulta(query_b6, "output_B6.txt")
salvar_consulta(query_b7, "output_B7.txt")
salvar_consulta(query_b8, "output_B8.txt")
salvar_consulta(query_b9, "output_B9.txt")
salvar_consulta(query_b10, "output_B10.txt")
salvar_consulta(query_c1, "output_C1.txt")
salvar_consulta(query_c2, "output_C2.txt")
salvar_consulta(query_c3, "output_C3.txt")
print("\nProcesso concluído.")