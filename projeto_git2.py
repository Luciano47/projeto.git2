#!/usr/bin/env python3
"""Simulador de fluxo Git em memória: init, add, commit, status e log.

Mostra, sem tocar em nenhum repositório de verdade, como um arquivo
passa de "modificado" para "preparado" (staged) e depois vira commit.

Uso:
    python3 projeto_git2.py           # demo do fluxo completo
    python3 projeto_git2.py --teste   # roda os testes internos
"""

import hashlib
import sys


class RepositorioSimulado:
    def __init__(self, nome):
        self.nome = nome
        self.inicializado = False
        self.modificados = set()   # arquivos alterados, ainda não preparados
        self.preparados = set()    # staging area (depois do git add)
        self.commits = []          # histórico: dicts com hash, mensagem, arquivos

    def init(self):
        self.inicializado = True
        return f"Repositório '{self.nome}' inicializado (git init)"

    def _exigir_init(self):
        if not self.inicializado:
            raise RuntimeError("rode git init antes")

    def modificar(self, arquivo):
        self._exigir_init()
        self.modificados.add(arquivo)
        return f"arquivo modificado: {arquivo}"

    def add(self, arquivo):
        self._exigir_init()
        if arquivo not in self.modificados:
            raise ValueError(f"nada para adicionar: {arquivo} não foi modificado")
        self.modificados.discard(arquivo)
        self.preparados.add(arquivo)
        return f"preparado (git add): {arquivo}"

    def commit(self, mensagem):
        self._exigir_init()
        if not self.preparados:
            raise ValueError("nada preparado: rode git add antes do commit")
        arquivos = sorted(self.preparados)
        digest = hashlib.sha1(
            (mensagem + "|".join(arquivos) + str(len(self.commits))).encode()
        ).hexdigest()[:7]
        self.commits.append({"hash": digest, "mensagem": mensagem,
                             "arquivos": arquivos})
        self.preparados.clear()
        return f"commit {digest}: {mensagem} ({len(arquivos)} arquivo(s))"

    def status(self):
        linhas = [f"status de '{self.nome}':"]
        linhas.append(f"   modificados: {sorted(self.modificados) or 'nenhum'}")
        linhas.append(f"   preparados:  {sorted(self.preparados) or 'nenhum'}")
        linhas.append(f"   commits:     {len(self.commits)}")
        return "\n".join(linhas)

    def log(self):
        if not self.commits:
            return "nenhum commit ainda"
        return "\n".join(
            f"   {c['hash']} - {c['mensagem']} [{', '.join(c['arquivos'])}]"
            for c in reversed(self.commits))


def demo():
    repo = RepositorioSimulado("meu-projeto")
    print(repo.init())
    print(repo.modificar("programa.py"))
    print(repo.modificar("README.md"))
    print(repo.status())
    print(repo.add("programa.py"))
    print(repo.add("README.md"))
    print(repo.commit("Primeiro commit: programa e README"))
    print(repo.modificar("programa.py"))
    print(repo.add("programa.py"))
    print(repo.commit("Melhora o programa"))
    print("\n" + repo.status())
    print("\nHistórico (git log):")
    print(repo.log())


def testar():
    repo = RepositorioSimulado("teste")
    try:
        repo.modificar("a.py")
        raise AssertionError("sem init deveria dar erro")
    except RuntimeError:
        pass
    repo.init()
    repo.modificar("a.py")
    try:
        repo.commit("cedo demais")
        raise AssertionError("commit sem add deveria dar erro")
    except ValueError:
        pass
    repo.add("a.py")
    saida = repo.commit("Primeiro commit")
    assert "Primeiro commit" in saida and len(repo.commits) == 1
    assert repo.commits[0]["arquivos"] == ["a.py"]
    assert len(repo.commits[0]["hash"]) == 7
    assert "commits:     1" in repo.status()
    assert repo.commits[0]["hash"] in repo.log()
    print("OK - projeto_git2.py: todos os testes passaram")


if __name__ == "__main__":
    if "--teste" in sys.argv:
        testar()
    else:
        demo()
