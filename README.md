# Projeto Git 2 — Simulador de fluxo Git 🌿

Simulador em Python (só biblioteca padrão) que mostra, **em memória e sem tocar em nenhum repositório de verdade**, como funciona o fluxo básico do Git: `init`, modificar arquivo, `add` (preparar), `commit`, `status` e `log` (histórico).

## Como rodar

```bash
python3 projeto_git2.py           # demonstração do fluxo completo
python3 projeto_git2.py --teste   # roda os testes internos
```

## O que o programa faz

- Classe `RepositorioSimulado` com as três áreas do Git: modificados, preparados (staging) e commits
- Gera um hash curto de 7 caracteres para cada commit, como o Git de verdade
- Erros claros quando a ordem é quebrada (commit sem `add`, uso sem `init`)
- Mostra `status` e histórico (`log`) do mais novo para o mais antigo
- Tem modo de teste com verificações (`assert`) que imprime `OK` se tudo passar
