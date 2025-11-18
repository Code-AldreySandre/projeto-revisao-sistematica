import os
import sys
from bib_filter import filtrar_bib_por_status, salvar_bib # Importa as funções

# --- CONFIGURAÇÃO ---
# Nomes dos arquivos que você pode querer mudar
NOME_BIB_ENTRADA = "my_library_completa.bib"
NOME_BIB_INCLUIDOS = "artigos_incluidos.bib"
NOME_BIB_EXCLUIDOS = "artigos_excluidos_ci.bib"
NOME_BIB_PENDENTES = "artigos_pendentes.bib"
# --------------------

def run():
    """
    Executa o processo principal de filtragem.
    """
    
    # Constrói os caminhos dinamicamente
    try:
        # __file__ é o caminho deste script (main.py)
        script_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(script_dir) # Sobe um nível (para a raiz do projeto)
    except NameError:
        # Fallback caso __file__ não esteja definido (ex: em um notebook)
        project_root = os.path.abspath(os.path.join(os.getcwd(), '..'))

    # Define os caminhos de dados
    data_raw_path = os.path.join(project_root, "data", "raw")
    data_processed_path = os.path.join(project_root, "data", "processed")
    
    # Monta os caminhos completos dos arquivos
    arquivo_entrada = os.path.join(data_raw_path, NOME_BIB_ENTRADA)
    arquivo_saida_inc = os.path.join(data_processed_path, NOME_BIB_INCLUIDOS)
    arquivo_saida_exc = os.path.join(data_processed_path, NOME_BIB_EXCLUIDOS)
    arquivo_saida_pen = os.path.join(data_processed_path, NOME_BIB_PENDENTES)

    print("Iniciando processo de filtragem do BibTeX...")
    print(f"Lendo de: {arquivo_entrada}\n")

    # 1. Executa a filtragem
    incluidos, excluidos, pendentes = filtrar_bib_por_status(arquivo_entrada)
    
    # Verifica se a leitura falhou (ex: arquivo não encontrado)
    if incluidos is None:
        print("\nProcesso falhou. Verifique o caminho e o nome do arquivo de entrada.")
        sys.exit(1) # Encerra o script com código de erro

    print("\nProcessamento concluído. Salvando arquivos...")

    # 2. Salva os resultados (apenas se a lista não estiver vazia)
    if incluidos:
        salvar_bib(arquivo_saida_inc, incluidos)
    else:
        print("  -> Nenhum artigo 'Incluído' (✅) encontrado.")
        
    if excluidos:
        salvar_bib(arquivo_saida_exc, excluidos)
    else:
        print("  -> Nenhum artigo 'Excluído' (❌) encontrado.")

    if pendentes:
        salvar_bib(arquivo_saida_pen, pendentes)
    else:
        print("  -> Nenhum artigo 'Pendente' (sem marca) encontrado.")
    
    print("\n--- Processo Finalizado ---")
    print(f"Total Incluídos: {len(incluidos)}")
    print(f"Total Excluídos: {len(excluidos)}")
    print(f"Total Pendentes: {len(pendentes)}")
    print("------------------------------")

# Garante que o script só execute quando chamado diretamente
if __name__ == "__main__":
    run()