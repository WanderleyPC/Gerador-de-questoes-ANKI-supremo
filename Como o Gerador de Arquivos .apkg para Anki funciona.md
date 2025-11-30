# Gerador de Arquivos .apkg para Anki

## 📋 Descrição

O **3. Gerador_anki.py** é um programa Python que automatiza a criação de arquivos `.apkg` para o Anki. Ele processa automaticamente todos os decks dentro da pasta `Pasta do ANKI`, gerando um arquivo `.apkg` para cada deck principal com sua hierarquia completa de subdecks e flashcards.

## 🎯 Funcionalidades Principais

- **Processamento Automático**: Varre recursivamente toda a estrutura de diretórios em `Pasta do ANKI`
- **Hierarquia de Decks**: Mantém a estrutura de pastas como hierarquia de decks no Anki (usando `::` como separador)
- **Suporte a Cloze Deletions**: Processa flashcards com oclusões no formato `{{c1::texto}}`
- **Múltiplos Formatos**: Suporta dois formatos de arquivo `questões.md`:
  - Formato simples com cloze deletions
  - Formato de importação do Anki (com `#separator:tab` e `#html:true`)
- **Geração Organizada**: Salva todos os arquivos `.apkg` no diretório `ANKI_gerado`
- **Estatísticas Detalhadas**: Exibe informações sobre subdecks e flashcards processados

## 📁 Estrutura de Diretórios Esperada

```
Gerador de questões supremo/
├── 3. Gerador_anki.py
├── Pasta do ANKI/
│   ├── Deck Principal 1/
│   │   ├── questões.md
│   │   ├── Subdeck A/
│   │   │   └── questões.md
│   │   └── Subdeck B/
│   │       └── questões.md
│   └── Deck Principal 2/
│       └── questões.md
└── ANKI_gerado/
    ├── Deck Principal 1.apkg
    └── Deck Principal 2.apkg
```

## 🔧 Requisitos

### Dependências

- **Python 3.6+**
- **genanki**: Biblioteca para geração de arquivos Anki

### Instalação

```bash
pip install genanki
```

## 🚀 Como Usar

### Execução Básica

```bash
python "3. Gerador_anki.py"
```

### Processo de Execução

1. O programa busca a pasta `Pasta do ANKI` no mesmo diretório do script
2. Identifica todos os decks principais (pastas de primeiro nível)
3. Para cada deck principal:
   - Varre recursivamente todos os subdiretórios
   - Processa arquivos `questões.md` encontrados
   - Extrai flashcards com cloze deletions
   - Mantém a hierarquia de pastas como hierarquia de decks
4. Gera um arquivo `.apkg` para cada deck principal no diretório `ANKI_gerado`
5. Exibe estatísticas detalhadas do processamento

## 📝 Formato dos Arquivos `questões.md`

### Formato Simples

```markdown
{{c1::A hipertensão arterial}} é uma doença cardiovascular crônica.
O diagnóstico é feito quando a pressão arterial é {{c1::≥140/90 mmHg}}.
```

### Formato de Importação do Anki

```
#separator:tab
#html:true
{{c1::A hipertensão arterial}} é uma doença cardiovascular crônica.
O diagnóstico é feito quando a pressão arterial é {{c1::≥140/90 mmHg}}.
```

### Regras de Formatação

- Cada linha com `{{c1::texto}}` se torna um flashcard
- Linhas vazias são ignoradas
- Linhas começando com `#` são tratadas como metadados
- Suporta múltiplas oclusões: `{{c1::texto1}}` e `{{c2::texto2}}`
- Suporta HTML dentro das oclusões

## 🏗️ Arquitetura do Código

### Classe Principal: `DeckProcessor`

Responsável por processar um deck principal e todos seus subdecks.

#### Métodos Principais

| Método | Descrição |
|--------|-----------|
| `__init__(deck_path, deck_name)` | Inicializa o processador com caminho e nome do deck |
| `parse_flashcards(content)` | Extrai flashcards do conteúdo de `questões.md` |
| `create_cloze_note(text)` | Cria uma nota do tipo Cloze para o Anki |
| `process_questoes_file(file_path, deck)` | Processa um arquivo `questões.md` e adiciona flashcards ao deck |
| `get_or_create_deck(deck_path)` | Obtém ou cria um deck para o caminho especificado |
| `scan_directory(current_path, parent_deck_name)` | Varre recursivamente a estrutura de diretórios |
| `generate_apkg(output_dir)` | Gera o arquivo `.apkg` final |

### Funções Auxiliares

- **`find_main_decks(anki_folder)`**: Identifica todos os decks principais na pasta do Anki
- **`main()`**: Função principal que coordena todo o processo

## 🎨 Modelo de Flashcard

O programa utiliza o modelo **Cloze** padrão do Anki com as seguintes características:

### Campos
- **Text**: Conteúdo principal com oclusões
- **Extra**: Campo adicional (opcional)

### Template
- **Frente**: `{{cloze:Text}}`
- **Verso**: `{{cloze:Text}}<br>{{Extra}}`

### Estilo CSS
```css
.card {
  font-family: arial;
  font-size: 20px;
  text-align: center;
  color: black;
  background-color: white;
}

.cloze {
  font-weight: bold;
  color: blue;
}

.nightMode .cloze {
  color: lightblue;
}
```

## 📊 Exemplo de Saída

```
============================================================
  GERADOR DE ARQUIVOS .APKG PARA ANKI
============================================================

Processando: C:\...\Pasta do ANKI
Salvando em: C:\...\ANKI_gerado

📚 Encontrados 2 deck(s) principal(is):
   • HAS
   • Anatomia

Deck: HAS
  ├── Subdecks encontrados: 4
  ├── Total de flashcards: 127
  └── Arquivo gerado: HAS.apkg

Deck: Anatomia
  ├── Subdecks encontrados: 8
  ├── Total de flashcards: 243
  └── Arquivo gerado: Anatomia.apkg

============================================================
✓ Processamento concluído!
✓ 2 arquivo(s) .apkg gerado(s) com sucesso.
============================================================

Arquivos gerados:
  • C:\...\ANKI_gerado\HAS.apkg
  • C:\...\ANKI_gerado\Anatomia.apkg
```

## 🔍 Hierarquia de Decks

A estrutura de pastas é convertida em hierarquia de decks usando `::` como separador:

```
Pasta do ANKI/
└── HAS/
    ├── Epidemiologia/
    │   └── Prevalência/
    └── Diagnóstico/

Resultado no Anki:
├── HAS
├── HAS::Epidemiologia
├── HAS::Epidemiologia::Prevalência
└── HAS::Diagnóstico
```

## ⚠️ Tratamento de Erros

O programa inclui tratamento robusto de erros:

- **Biblioteca não instalada**: Verifica se `genanki` está instalado
- **Encoding UTF-8**: Configura automaticamente para Windows
- **Arquivos corrompidos**: Captura e reporta erros ao processar arquivos
- **Pasta inexistente**: Verifica se `Pasta do ANKI` existe

## 🛠️ Configuração Técnica

### Geração de IDs

- Cada deck recebe um ID único aleatório entre `2^30` e `2^31`
- Garante que não haja conflitos ao importar múltiplos decks

### Compatibilidade

- **Sistema Operacional**: Windows, Linux, macOS
- **Python**: 3.6 ou superior
- **Anki**: Compatível com todas as versões modernas

## 📌 Notas Importantes

1. **Nome do Arquivo**: Os arquivos de questões devem se chamar exatamente `questões.md` (com acento)
2. **Estrutura Obrigatória**: Cada deck principal deve estar em uma pasta separada dentro de `Pasta do ANKI`
3. **Formato de Oclusão**: Use sempre o formato `{{c1::texto}}` para cloze deletions
4. **Diretório de Saída**: Os arquivos `.apkg` são sempre salvos em `ANKI_gerado`
5. **Sobrescrita**: Se um arquivo `.apkg` já existir, ele será sobrescrito

## 🔄 Fluxo de Processamento

```mermaid
graph TD
    A[Início] --> B[Localizar Pasta do ANKI]
    B --> C[Criar diretório ANKI_gerado]
    C --> D[Identificar decks principais]
    D --> E{Decks encontrados?}
    E -->|Não| F[Exibir erro e sair]
    E -->|Sim| G[Para cada deck principal]
    G --> H[Criar DeckProcessor]
    H --> I[Escanear diretórios recursivamente]
    I --> J[Processar arquivos questões.md]
    J --> K[Extrair flashcards]
    K --> L[Criar notas Cloze]
    L --> M[Gerar arquivo .apkg]
    M --> N{Mais decks?}
    N -->|Sim| G
    N -->|Não| O[Exibir estatísticas finais]
    O --> P[Fim]
```

## 🎓 Casos de Uso

### Estudante de Medicina
Organize seus flashcards por disciplina e tópico:
```
Pasta do ANKI/
├── Anatomia/
│   ├── Sistema Cardiovascular/
│   ├── Sistema Respiratório/
│   └── Sistema Digestivo/
└── Fisiologia/
    ├── Cardiovascular/
    └── Renal/
```

### Preparação para Concursos
Estruture por matéria e assunto:
```
Pasta do ANKI/
├── Direito Constitucional/
│   ├── Direitos Fundamentais/
│   └── Organização do Estado/
└── Direito Administrativo/
    ├── Atos Administrativos/
    └── Licitações/
```

## 📚 Integração com Outros Scripts

Este programa faz parte de um sistema maior:

1. **1. Controlador.md**: Define prompts para geração de questões
2. **2. formatar_questões.py**: Formata arquivos markdown para o padrão Anki
3. **3. Gerador_anki.py**: Gera arquivos `.apkg` (este programa)

## 🐛 Solução de Problemas

### Erro: "biblioteca 'genanki' não encontrada"
```bash
pip install genanki
```

### Erro: "Pasta 'Pasta do ANKI' não encontrada"
- Verifique se a pasta existe no mesmo diretório do script
- Certifique-se de que o nome está correto (com espaços)

### Nenhum flashcard encontrado
- Verifique se os arquivos se chamam `questões.md` (com acento)
- Confirme que as oclusões estão no formato `{{c1::texto}}`
- Verifique se há linhas vazias ou comentários indesejados

### Caracteres especiais não aparecem corretamente
- O programa já configura UTF-8 automaticamente
- Se o problema persistir, verifique o encoding dos arquivos `questões.md`

## 📄 Licença

Este programa é parte de um projeto pessoal de geração de questões para Anki.

## 👤 Autor

Desenvolvido para automatizar a criação de decks Anki a partir de arquivos markdown estruturados.

---

**Última atualização**: Novembro de 2025
