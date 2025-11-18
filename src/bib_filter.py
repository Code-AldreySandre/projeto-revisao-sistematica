# src/bib_filter.py
import re
import os
import sys

def salvar_bib(caminho_saida, entradas):
    """
    Função auxiliar para salvar uma lista de entradas em um arquivo .bib.
    Garante que o diretório exista.
    """
    try:
        # Garante que o diretório de saída  exista lol
        os.makedirs(os.path.dirname(caminho_saida), exist_ok=True)
        
        with open(caminho_saida, "w", encoding="utf-8") as f:
            f.write("\n\n".join(entradas))
            
        print(f"  -> Arquivo salvo: {caminho_saida} ({len(entradas)} entradas)")
        
    except Exception as e:
        print(f"Erro crítico ao salvar '{caminho_saida}': {e}")

def filtrar_bib_por_status(caminho_bib):
    """
    Lê um arquivo .bib e o divide em três listas (incluídos, excluídos, pendentes)
    com base nos tags ✅ (incluídos) ou ❌ (excluídos) no campo 'keywords'.
    
    Retorna:
        (list, list, list): Tupla com (incluidos, excluidos, pendentes)
        Retorna (None, None, None) se o arquivo de entrada não for encontrado.
    """
    try:
        with open(caminho_bib, "r", encoding="utf-8") as f:
            conteudo = f.read()
    except FileNotFoundError:
        print(f"Erro: Arquivo de entrada não encontrado em '{caminho_bib}'")
        return None, None, None # Retorna None em caso de falha

    # Divide o .bib em entradas individuais
    entradas = re.split(r'\n\s*(?=@)', conteudo)

    incluidos = []
    excluidos = []
    pendentes = []
    total_entradas = 0

    for entrada in entradas:
        # Pula linhas em branco ou lixo no início do arquivo
        if not entrada.strip() or not entrada.startswith('@'):
            continue
        
        total_entradas += 1
        entrada_limpa = entrada.strip()

        # Busca pelo campo keywords (ignorando maiúsculas/minúsculas e { ou ")
        match = re.search(r'keyword[s]?\s*=\s*[{"](.*?)[}"]', entrada, flags=re.IGNORECASE | re.DOTALL)
        
        if match:
            keywords_str = match.group(1) # O conteúdo dentro das chaves/aspas
            
            if "✅" in keywords_str:
                incluidos.append(entrada_limpa)
            elif "❌" in keywords_str:
                excluidos.append(entrada_limpa)
            else:
                # Encontrou keywords, mas sem os símbolos
                pendentes.append(entrada_limpa)
        else:
            # Não encontrou o campo 'keywords'
            pendentes.append(entrada_limpa)
    
    print(f"Total de entradas lidas do .bib: {total_entradas}")
    return incluidos, excluidos, pendentes