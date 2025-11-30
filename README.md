# Gerador de Questões ANKI Supremo

## 📖 O que é este programa?

Este é um sistema automatizado para criar flashcards do Anki usando o **Antigravity da Google**. Ele foi projetado para gerar questões médicas de forma inteligente e organizá-las em arquivos `.apkg` prontos para importar no Anki.

## 🎯 Como funciona?

O sistema funciona em **3 etapas principais**:

### 1️⃣ Geração de Questões (Antigravity + Controlador)

O arquivo [`1. Controlador.md`](1.%20Controlador.md) contém **9 prompts especializados** para diferentes tipos de conteúdo médico:

- 📋 **Exames médicos** - Gera questões sobre exames e suas funções
- 💊 **Remédios** - Cria cards com mecanismo de ação, efeitos colaterais e função terapêutica
- 📊 **Classificações** - Gera questões sobre classificações médicas e subtipos
- 🔍 **Manobras semiológicas** - Cards com execução passo a passo e interpretação
- 📚 **Palavras desconhecidas** - Definições de termos médicos
- 🩺 **Critérios diagnósticos** - Valores de corte e scores diagnósticos
- ⚠️ **Complicações** - Fisiopatologia, manifestações e tratamento
- 🧬 **Fisiopatologia** - Mecanismos de doenças passo a passo
- 🩹 **Sinais e sintomas** - Técnica de execução e significado clínico

**Como usar:** O Antigravity lê o Controlador, cria uma estrutura de pastas dentro de `Pasta do ANKI/`, e gera arquivos `questões.md` com o conteúdo usando os prompts apropriados. Cada questão termina com o marcador `[+++]` para separação.

### 2️⃣ Formatação para o Anki (formatar_questões.py)

O script [`2. formatar_questões.py`](2.%20formatar_questões.py) converte as questões geradas para o formato que o Anki entende:

**O que ele faz:**
- 🔍 Busca recursivamente todos os arquivos `questões.md` na pasta do ANKI
- 🔄 Converte quebras de linha (`\n`) em tags HTML (`<br>`)
- 📦 Envolve cada questão em tags `<div>` para formatação
- ✅ Adiciona cabeçalhos especiais que o Anki reconhece:
  ```
  #separator:tab
  #html:true
  #tags column:18
  ```
- 💾 Sobrescreve os arquivos originais com a versão formatada

**Execução:**
```bash
python "2. formatar_questões.py"
```

### 3️⃣ Geração dos Arquivos .apkg (Gerador_anki.py)

O script [`3. Gerador_anki.py`](3.%20Gerador_anki.py) cria os arquivos finais para importar no Anki:

**O que ele faz:**
- 📂 Varre toda a estrutura de pastas em `Pasta do ANKI/`
- 🏗️ Mantém a hierarquia de pastas como decks e subdecks (usando `::` como separador)
- 📝 Extrai flashcards com cloze deletions no formato `{{c1::texto}}`
- 📦 Gera um arquivo `.apkg` separado para cada deck principal
- 💾 Salva todos os arquivos na pasta `ANKI_gerado/`

**Execução:**
```bash
python "3. Gerador_anki.py"
```

## 🗂️ Estrutura de Pastas

```
Gerador-de-questoes-ANKI-supremo/
├── 1. Controlador.md              # Prompts e instruções para o Antigravity
├── 2. formatar_questões.py        # Script de formatação
├── 3. Gerador_anki.py             # Script de geração de .apkg
├── Pasta do ANKI/                 # Onde ficam os decks
│   ├── HAS/                       # Deck principal (exemplo)
│   │   ├── questões.md
│   │   ├── Epidemiologia/         # Subdeck
│   │   │   └── questões.md
│   │   └── Diagnóstico/           # Subdeck
│   │       └── questões.md
└── ANKI_gerado/                   # Arquivos .apkg prontos
    └── HAS.apkg
```

## 🚀 Fluxo de Trabalho Completo

1. **Preparação:** Defina seus objetivos de estudo (ex: "Hipertensão Arterial")

2. **Geração com Antigravity:**
   - Abra o Antigravity da Google
   - Forneça os objetivos e tópicos
   - O Antigravity lê o `1. Controlador.md`
   - Ele cria a estrutura de pastas e gera as questões usando os prompts apropriados

3. **Formatação:**
   ```bash
   python "2. formatar_questões.py"
   ```
   Converte todas as questões para o formato Anki

4. **Geração dos arquivos:**
   ```bash
   python "3. Gerador_anki.py"
   ```
   Cria os arquivos `.apkg` na pasta `ANKI_gerado/`

5. **Importação:** Abra o Anki e importe os arquivos `.apkg` gerados

## 📋 Requisitos

- **Python 3.6+**
- **Biblioteca genanki:**
  ```bash
  pip install genanki
  ```
- **Antigravity da Google** (para geração automática de questões)

## 💡 Exemplo de Questão

Formato gerado pelo Antigravity:
```markdown
{{c1::A hipertensão arterial}} é definida como pressão arterial {{c2::≥140/90 mmHg}}.
[+++]
```

Após formatação (invisível para o usuário):
```
#separator:tab
#html:true
"<div><div style="text-align: justify;">{{c1::A hipertensão arterial}} é definida como pressão arterial {{c2::≥140/90 mmHg}}.</div></div>"
```

## ✨ Vantagens

- ✅ **Automação completa** - Do texto à importação no Anki
- ✅ **Organização hierárquica** - Decks e subdecks organizados automaticamente
- ✅ **Prompts especializados** - 9 tipos diferentes de questões médicas
- ✅ **Cloze deletions** - Formato ideal para memorização ativa
- ✅ **Escalável** - Processa múltiplos decks simultaneamente

## 📝 Notas Importantes

- Os arquivos de questões devem se chamar **exatamente** `questões.md` (com acento)
- Cada questão deve terminar com `[+++]` para separação
- Use sempre o formato `{{c1::texto}}` para cloze deletions
- O Antigravity deve ter acesso ao arquivo `1. Controlador.md` para funcionar corretamente

## 🎓 Desenvolvido para

Estudantes de medicina e profissionais da saúde que desejam criar flashcards de forma rápida e organizada usando IA.

---

**Última atualização:** Novembro de 2025
