#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerador de Arquivos .apkg para Anki

Este programa processa automaticamente todos os decks dentro de '@Pasta do ANKI',
gerando um arquivo .apkg para cada deck principal com sua hierarquia completa
de subdecks e flashcards.
"""

import os
import sys
import re
import random
from pathlib import Path
from typing import List, Dict, Tuple

# Configurar encoding UTF-8 para evitar erros no console
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')


try:
    import genanki
except ImportError:
    print("❌ Erro: biblioteca 'genanki' não encontrada.")
    print("   Execute: pip install genanki")
    exit(1)


class DeckProcessor:
    """Processa um deck principal e todos seus subdecks."""
    
    def __init__(self, deck_path: Path, deck_name: str):
        self.deck_path = deck_path
        self.deck_name = deck_name
        self.deck_id = random.randrange(1 << 30, 1 << 31)
        self.main_deck = genanki.Deck(self.deck_id, deck_name)
        self.total_flashcards = 0
        self.total_subdecks = 0
        self.deck_map = {}  # Mapeia caminhos para objetos Deck
        
        # Modelo Cloze padrão do Anki
        self.cloze_model = genanki.Model(
            random.randrange(1 << 30, 1 << 31),
            'Cloze Model',
            fields=[
                {'name': 'Text'},
                {'name': 'Extra'},
            ],
            templates=[
                {
                    'name': 'Cloze',
                    'qfmt': '{{cloze:Text}}',
                    'afmt': '{{cloze:Text}}<br>{{Extra}}',
                },
            ],
            model_type=genanki.Model.CLOZE,
            css='.card {\n font-family: arial;\n font-size: 20px;\n text-align: center;\n color: black;\n background-color: white;\n}\n\n.cloze {\n font-weight: bold;\n color: blue;\n}\n.nightMode .cloze {\n color: lightblue;\n}'
        )
    
    def parse_flashcards(self, content: str) -> List[str]:
        """
        Extrai flashcards de conteúdo de questoes.md.
        Suporta dois formatos:
        1. Formato simples: linhas com cloze deletions {{c1::texto}}
        2. Formato de importação Anki: com #separator:tab e #html:true
        
        Args:
            content: Conteúdo do arquivo questoes.md
            
        Returns:
            Lista de flashcards válidos
        """
        flashcards = []
        lines = content.split('\n')
        
        # Detectar se é formato de importação do Anki
        is_anki_import_format = False
        for line in lines[:10]:  # Verificar primeiras 10 linhas
            if line.strip().startswith('#separator:') or line.strip().startswith('#html:'):
                is_anki_import_format = True
                break
        
        if is_anki_import_format:
            # Parser para formato de importação do Anki
            for line in lines:
                # Ignorar linhas vazias
                if not line.strip():
                    continue
                
                # Ignorar metadados (linhas que começam com #)
                if line.strip().startswith('#'):
                    continue
                
                # Verificar se a linha contém oclusões
                if re.search(r'\{\{c\d+::.+?\}\}', line):
                    # Remover aspas externas se presentes
                    cleaned_line = line.strip()
                    if cleaned_line.startswith('"') and cleaned_line.endswith('"'):
                        cleaned_line = cleaned_line[1:-1]
                    
                    # Substituir aspas duplas escapadas por aspas simples
                    cleaned_line = cleaned_line.replace('""', '"')
                    
                    flashcards.append(cleaned_line)
        else:
            # Parser para formato simples (compatibilidade retroativa)
            for line in lines:
                # Ignorar linhas vazias
                if not line.strip():
                    continue
                
                # Ignorar metadados (linhas que começam com #)
                if line.strip().startswith('#'):
                    continue
                
                # Verificar se a linha contém oclusões
                if re.search(r'\{\{c\d+::.+?\}\}', line):
                    flashcards.append(line.strip())
        
        return flashcards
    
    def create_cloze_note(self, text: str) -> genanki.Note:
        """
        Cria uma nota do tipo Cloze.
        
        Args:
            text: Texto com oclusões no formato {{c1::texto}}
            
        Returns:
            Objeto Note do genanki
        """
        return genanki.Note(
            model=self.cloze_model,
            fields=[text, '']
        )
    
    def process_questoes_file(self, file_path: Path, deck: genanki.Deck) -> int:
        """
        Processa um arquivo questoes.md e adiciona flashcards ao deck.
        
        Args:
            file_path: Caminho para o arquivo questoes.md
            deck: Deck onde adicionar os flashcards
            
        Returns:
            Número de flashcards adicionados
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            flashcards = self.parse_flashcards(content)
            
            for flashcard in flashcards:
                note = self.create_cloze_note(flashcard)
                deck.add_note(note)
            
            return len(flashcards)
        
        except Exception as e:
            print(f"   ⚠️  Erro ao processar {file_path.name}: {e}")
            return 0
    
    def get_or_create_deck(self, deck_path: str) -> genanki.Deck:
        """
        Obtém ou cria um deck para o caminho especificado.
        
        Args:
            deck_path: Caminho do deck (ex: "HAS::Objetivo 1")
            
        Returns:
            Objeto Deck
        """
        if deck_path in self.deck_map:
            return self.deck_map[deck_path]
        
        deck_id = random.randrange(1 << 30, 1 << 31)
        deck = genanki.Deck(deck_id, deck_path)
        self.deck_map[deck_path] = deck
        
        return deck
    
    def scan_directory(self, current_path: Path, parent_deck_name: str = None) -> None:
        """
        Varre recursivamente a estrutura de diretórios.
        
        Args:
            current_path: Caminho atual sendo processado
            parent_deck_name: Nome do deck pai (para construir hierarquia)
        """
        # Determinar nome do deck atual
        if parent_deck_name is None:
            current_deck_name = self.deck_name
        else:
            folder_name = current_path.name
            current_deck_name = f"{parent_deck_name}::{folder_name}"
        
        # Obter ou criar deck para este nível
        if current_deck_name == self.deck_name:
            current_deck = self.main_deck
        else:
            current_deck = self.get_or_create_deck(current_deck_name)
            self.total_subdecks += 1
        
        # Processar arquivo questoes.md se existir
        questoes_file = current_path / 'questões.md'
        if questoes_file.exists():
            count = self.process_questoes_file(questoes_file, current_deck)
            self.total_flashcards += count
        
        # Processar subdiretórios
        for item in current_path.iterdir():
            if item.is_dir():
                self.scan_directory(item, current_deck_name)
    
    def generate_apkg(self, output_dir: Path) -> str:
        """
        Gera o arquivo .apkg.
        
        Args:
            output_dir: Diretório onde salvar o arquivo
            
        Returns:
            Caminho do arquivo gerado
        """
        # Criar package com todos os decks
        package = genanki.Package([self.main_deck] + list(self.deck_map.values()))
        
        # Nome do arquivo de saída
        output_file = output_dir / f"{self.deck_name}.apkg"
        
        # Gerar arquivo
        package.write_to_file(str(output_file))
        
        return str(output_file)


def find_main_decks(anki_folder: Path) -> List[Tuple[str, Path]]:
    """
    Identifica todos os decks principais em @Pasta do ANKI.
    
    Args:
        anki_folder: Caminho para @Pasta do ANKI
        
    Returns:
        Lista de tuplas (nome_deck, caminho_deck)
    """
    main_decks = []
    
    if not anki_folder.exists():
        print(f"❌ Erro: Pasta '{anki_folder}' não encontrada.")
        return main_decks
    
    for item in anki_folder.iterdir():
        if item.is_dir():
            deck_name = item.name
            main_decks.append((deck_name, item))
    
    return main_decks


def main():
    """Função principal do programa."""
    
    print("=" * 60)
    print("  GERADOR DE ARQUIVOS .APKG PARA ANKI")
    print("=" * 60)
    print()
    
    # Caminho para @Pasta do ANKI
    script_dir = Path(__file__).parent
    anki_folder = script_dir / "Pasta do ANKI"
    
    # Caminho para o diretório de saída ANKI_gerado
    output_dir = script_dir / "ANKI_gerado"
    
    # Criar diretório ANKI_gerado se não existir
    output_dir.mkdir(exist_ok=True)
    
    print(f"Processando: {anki_folder}")
    print(f"Salvando em: {output_dir}")
    print()
    
    # Encontrar todos os decks principais
    main_decks = find_main_decks(anki_folder)
    
    if not main_decks:
        print("❌ Nenhum deck encontrado em '@Pasta do ANKI'.")
        return
    
    print(f"📚 Encontrados {len(main_decks)} deck(s) principal(is):")
    for deck_name, _ in main_decks:
        print(f"   • {deck_name}")
    print()
    
    # Processar cada deck principal
    generated_files = []
    
    for deck_name, deck_path in main_decks:
        print(f"Deck: {deck_name}")
        
        # Criar processador
        processor = DeckProcessor(deck_path, deck_name)
        
        # Escanear estrutura
        processor.scan_directory(deck_path)
        
        # Gerar arquivo .apkg no diretório ANKI_gerado
        output_file = processor.generate_apkg(output_dir)
        generated_files.append(output_file)
        
        # Exibir estatísticas
        print(f"  ├── Subdecks encontrados: {processor.total_subdecks}")
        print(f"  ├── Total de flashcards: {processor.total_flashcards}")
        print(f"  └── Arquivo gerado: {Path(output_file).name}")
        print()
    
    # Resumo final
    print("=" * 60)
    print(f"✓ Processamento concluído!")
    print(f"✓ {len(generated_files)} arquivo(s) .apkg gerado(s) com sucesso.")
    print("=" * 60)
    print()
    print("Arquivos gerados:")
    for file_path in generated_files:
        print(f"  • {file_path}")
    print()


if __name__ == "__main__":
    main()
