# Demo Workshop — Guia de Uso

Pasta com código pronto para cada demo ao vivo dos Módulos 5 e 6.
Cada lab tem um par **antes/** (código com problemas) e **depois/** (resultado esperado),
mais o artefato Copilot que faz a transformação.

---

## Estrutura da pasta

```
demo-workshop/
├── .github/
│   ├── copilot-instructions.md          ← LAB 1 · instruções globais
│   ├── instructions/
│   │   └── tests.instructions.md        ← LAB 2 · instruções por contexto
│   ├── agents/
│   │   └── security-reviewer.agent.md   ← LAB 6 · agente especializado
│   └── skills/
│       ├── greet-user/SKILL.md          ← LAB 3 · hello world skill
│       └── react-component-standards/   ← LAB 4 · skill com recursos
│           ├── SKILL.md
│           └── examples/Button.tsx
├── .vscode/
│   └── mcp.json                         ← LAB 5 · GitHub MCP + Playwright
├── backend/
│   ├── antes/  ← código Python com problemas (use para demo)
│   └── depois/ ← código correto (mostre como referência)
├── frontend/
│   ├── antes/  ← componentes React com problemas
│   └── depois/ ← componentes corretos
└── tests/
    ├── antes/  ← testes mal escritos
    └── depois/ ← testes no padrão correto
```

---

## LAB 1 — copilot-instructions.md

**Objetivo:** mostrar como o arquivo de instruções globais transforma sugestões genéricas em código alinhado ao projeto.

**Artefato:** `.github/copilot-instructions.md`

**Roteiro:**
1. Abra `backend/antes/contrato_service.py` — mostre os problemas (SQL injection, sem tipos, PII em print, sem validação de vigência)
2. Abra o Copilot Chat e peça: _"Como devo estruturar um novo service neste projeto?"_ → resposta genérica
3. Crie `.github/copilot-instructions.md`
4. Faça a mesma pergunta → agora cita FastAPI, SQLAlchemy, snake_case, português
5. Peça: _"Crie um ContratoService com método criar que valida vigência mínima"_
6. Compare o resultado com `backend/depois/contrato_service.py`

**Problemas no código "antes":**
- SQL concatenado (injection)
- Credenciais hardcoded
- Sem type hints
- Nomes em inglês misturados
- PII exposto em `print()`
- Sem validação dos 30 dias mínimos de vigência
- Fatura cancelada sendo reaberta (regra de negócio violada)

---

## LAB 2 — Instruções por Contexto (applyTo)

**Objetivo:** mostrar que instruções podem ser ativadas apenas para tipos de arquivo específicos.

**Artefato:** `.github/instructions/tests.instructions.md` (applyTo: `**/*.test.{ts,tsx,py}`)

**Roteiro:**
1. Abra `tests/antes/test_contrato_service.py` — mostre problemas (nomes genéricos, hardcode, sem AAA, sem factories)
2. Abra um arquivo `.ts` qualquer e peça para criar um teste → sem o contexto certo
3. Crie `.github/instructions/tests.instructions.md` (já pronto)
4. Abra um arquivo `.test.ts` e peça o mesmo → agora usa describe/it, factories, AAA
5. Mude para um arquivo `.ts` normal → a instrução de teste não aparece mais
6. Compare com `tests/depois/test_contrato_service.py`

**Problemas no código "antes":**
- Nomes de teste: `test1`, `test2` (sem descrever o cenário)
- Valores hardcoded: `client_id=1`, `valor=50000`
- Testa implementação: `assert_called()` ao invés de comportamento
- `except: pass` silenciando falhas
- Sem cobertura de casos de erro (vigência, conflito de interesse)

---

## LAB 3 — Hello World Skill

**Objetivo:** criar a primeira Agent Skill e entender a estrutura do SKILL.md.

**Artefato:** `.github/skills/greet-user/SKILL.md`

**Roteiro:**
1. Mostre a estrutura do arquivo `SKILL.md` (frontmatter + body)
2. Explique que `description` é o gatilho de ativação
3. No Copilot Chat: _"Gera uma saudação para a usuária Ana que acabou de entrar no sistema"_
4. Mostre que o Copilot seguiu o template do SKILL.md (saudação com dia da semana, 3 dicas, próximo passo)
5. Troque o nome e peça novamente → skill reutilizável

---

## LAB 4 — Skill com Recursos do Projeto

**Objetivo:** mostrar uma skill com pasta de exemplos e como ela guia o Copilot com código real de referência.

**Artefato:** `.github/skills/react-component-standards/SKILL.md` + `examples/Button.tsx`

**Roteiro:**
1. Mostre `frontend/antes/ContratoCard.jsx` — lista os problemas em voz alta:
   - Sem TypeScript
   - CSS inline
   - `<div>` clicável (não acessível)
   - PII exposto (CPF, email)
   - Cores hardcoded para status
2. No Copilot Chat (com arquivo `.jsx` aberto): _"Refatore este componente seguindo os padrões do projeto"_
3. Mostre que a skill foi ativada e o Copilot usou `Button.tsx` como referência
4. Compare o resultado com `frontend/depois/ContratoCard.tsx`

**Diferenças antes → depois:**
| Problema | Antes | Depois |
|---|---|---|
| Tipagem | `.jsx` sem tipos | `.tsx` com interface de props |
| Estilo | `style={{}}` inline | classes Tailwind |
| Interação | `<div onClick>` | `<button>` com aria-label |
| PII | exibe CPF e email | apenas ID mascarado |
| Status | string de cor hardcoded | mapa de variantes tipado |
| Semântica | `<div>` genérico | `<article>`, `<dl>`, `<time>` |

---

## LAB 5 — GitHub MCP Server

**Objetivo:** conectar o Copilot ao GitHub real via MCP e executar ações com OAuth (sem token manual).

**Artefato:** `.vscode/mcp.json`

**Roteiro:**
1. Mostre o arquivo `.vscode/mcp.json` (já pronto) com GitHub MCP + Playwright
2. Explique os dois transportes: `"type": "http"` (remoto/OAuth) vs `"type": "stdio"` (local/npx)
3. O VS Code detecta o arquivo → diálogo de confiança → clique "Allow"
4. Copilot pede autenticação OAuth → clique "Authorize" (sem copiar nenhum token)
5. Teste de leitura: _"Liste as últimas 5 issues abertas deste repositório"_
6. Teste de escrita (com sandbox): _"Crie uma issue: 'Refatorar ContratoService' com labels: refactor, backend"_
7. Mostre a prévia antes de executar → sandbox em ação
8. Opcional — Playwright: _"Abra localhost:3000 e tire um screenshot da lista de contratos"_

---

## LAB 6 — Custom Agent (@security-reviewer)

**Objetivo:** criar um agente especializado e demonstrar como ele difere de instruções globais.

**Artefato:** `.github/agents/security-reviewer.agent.md`

**Roteiro:**
1. Abra `backend/antes/contrato_routes.py` — código cheio de falhas de segurança
2. Mostre o arquivo do agente: `name`, `description`, `tools`, persona e formato de resposta
3. No Copilot Chat: _"@security-reviewer revise o arquivo contrato_routes.py"_
4. O agente usa `read_file` para ler o arquivo e gera relatório com CRÍTICO/ALTO/MÉDIO/BAIXO
5. Mostre cada falha encontrada e aponte a linha correspondente no "antes"
6. Compare com `backend/depois/contrato_routes.py` como resultado esperado

**Falhas que o agente deve encontrar no "antes":**
- 🔴 CRÍTICO: SQL Injection em 3 endpoints (concatenação de string)
- 🔴 CRÍTICO: Senha hardcoded `"Admin@123!"`
- 🔴 CRÍTICO: API Key exposta `"sk-prod-abc123xyz789secret"`
- 🟠 ALTO: Autenticação ausente em todos os endpoints
- 🟠 ALTO: IDOR — qualquer usuário acessa qualquer contrato
- 🟠 ALTO: PII (nome, CPF) exposto em logs e respostas de erro
- 🟡 MÉDIO: CORS com `*` (allow all)
- 🟡 MÉDIO: `debug=True` e `host='0.0.0.0'` em produção
- 🔵 INFO: Sem rate limiting

---

## Prompts prontos para copiar durante a demo

### Lab 1
```
Como devo estruturar um novo service neste projeto?
```
```
Crie um ContratoService com método criar que valida vigência mínima de 30 dias e persiste no banco
```

### Lab 2
```
Crie testes para o método criar do ContratoService cobrindo vigência inválida e cliente inexistente
```

### Lab 3
```
Gera uma saudação para o usuário Carlos que acabou de entrar no sistema como Aprovador nível 2
```

### Lab 4
```
Refatore o componente ContratoCard seguindo os padrões do projeto
```
```
Crie um componente FaturaCard para exibir valor, vencimento e status de pagamento
```

### Lab 5
```
Liste as últimas 5 issues abertas deste repositório
```
```
Crie uma issue com título "Refatorar ContratoService para usar repository pattern" e labels: refactor, backend
```

### Lab 6
```
@security-reviewer revise o arquivo contrato_routes.py e classifique cada vulnerabilidade encontrada
```
