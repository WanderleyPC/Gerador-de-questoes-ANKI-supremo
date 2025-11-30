import os
from pathlib import Path

def processar_arquivo_markdown(caminho_entrada, caminho_saida):
    """
    Processa um arquivo markdown e converte para o formato Anki correto.
    """
    # Ler o arquivo markdown
    with open(caminho_entrada, 'r', encoding='utf-8') as arquivo:
        linhas = arquivo.readlines()
    
    # Preparar o conteúdo de saída com cabeçalho Anki
    conteudo_saida = '''#separator:tab
#html:true
#tags column:18
'''
    
    questao = ''
    # Processar cada linha
    for linha in linhas:
        # Pular as linhas de cabeçalho se já existirem
        if linha.strip().startswith('#separator:') or linha.strip().startswith('#html:') or linha.strip().startswith('#tags'):
            continue
            
        if '[+++]' in linha:
            # O anki interpreta o \n como uma quebra entre os cards. Use o <br> no lugar dela.
            questao = questao.replace('\n', '<br>')
            
            # Remover espaçamentos iniciais
            if questao[0:4] == '<br>':
                questao = questao[4:]
            
            # Adicionar o <div> texto do card </div> para delimitar o card
            questao = f'"<div><div style=""text-align: justify;"">{questao}</div></div>"\n'
            conteudo_saida += questao
            
            # Limpar a variável para a próxima questão
            questao = ''
        else:
            questao = questao + linha
    
    # Escrever o arquivo de saída
    with open(caminho_saida, 'w', encoding='utf-8') as arquivo:
        arquivo.write(conteudo_saida)
    
    return True

def processar_todos_questoes_md(pasta_base):
    """
    Processa todos os arquivos questoes.md dentro da pasta base.
    """
    pasta_base_path = Path(pasta_base)
    arquivos_processados = []
    
    # Encontrar todos os arquivos questoes.md
    for arquivo in pasta_base_path.rglob('questões.md'):
        print(f"Processando: {arquivo}")
        
        # Processar o arquivo (sobrescrever o mesmo arquivo)
        try:
            processar_arquivo_markdown(str(arquivo), str(arquivo))
            arquivos_processados.append(str(arquivo))
            print(f"  ✓ Processado com sucesso")
        except Exception as e:
            print(f"  ✗ Erro ao processar: {e}")
    
    return arquivos_processados

if __name__ == "__main__":
    # Pasta base onde estão os decks
    pasta_anki = r'c:\Users\wj511\Área de Trabalho\Meus projetos\Gerador-de-questoes-ANKI-supremo\Pasta do ANKI'
    
    print("="*60)
    print("  FORMATADOR DE ARQUIVOS MARKDOWN PARA ANKI")
    print("="*60)
    print()
    
    arquivos = processar_todos_questoes_md(pasta_anki)
    
    print()
    print("="*60)
    print(f"✓ Processamento concluído!")
    print(f"✓ {len(arquivos)} arquivo(s) processado(s)")
    print("="*60)
    print()
    print("Arquivos processados:")
    for arquivo in arquivos:
        print(f"  • {arquivo}")
