"""Modelo offline de controles de autenticação; nenhum acesso a redes."""
from dataclasses import dataclass
from collections import Counter


@dataclass(frozen=True)
class Evento:
    usuario: str
    senha_correta: bool
    segundo_fator: bool = False


@dataclass(frozen=True)
class Politica:
    max_falhas_conta: int | None = None
    limite_identidades: int | None = None
    exigir_mfa: bool = False


@dataclass(frozen=True)
class Resultado:
    permitidas: int
    falhas: int
    bloqueadas: int
    sucessos: int
    alertas: int


def avaliar(eventos: list[Evento], politica: Politica) -> Resultado:
    """Avalia uma janela sintética fixa, sem credenciais ou conexões reais."""
    falhas_por_usuario: Counter[str] = Counter()
    identidades: set[str] = set()
    permitidas = falhas = bloqueadas = sucessos = alertas = 0
    alerta_ativo = False
    for evento in eventos:
        atingiu_limite = (
            politica.max_falhas_conta is not None
            and falhas_por_usuario[evento.usuario] >= politica.max_falhas_conta
        )
        if atingiu_limite or alerta_ativo:
            bloqueadas += 1
            continue
        permitidas += 1
        if evento.senha_correta and (
            not politica.exigir_mfa or evento.segundo_fator
        ):
            sucessos += 1
            falhas_por_usuario[evento.usuario] = 0
            continue
        falhas += 1
        falhas_por_usuario[evento.usuario] += 1
        identidades.add(evento.usuario)
        if (
            politica.limite_identidades is not None
            and len(identidades) >= politica.limite_identidades
        ):
            alertas += 1
            alerta_ativo = True
    return Resultado(permitidas, falhas, bloqueadas, sucessos, alertas)


def cenarios() -> list[tuple[str, str, list[Evento], Politica]]:
    ftp = [Evento("lab-ftp", False)] * 4 + [Evento("lab-ftp", True)]
    web = [Evento("lab-web", False)] * 4 + [Evento("lab-web", True)]
    smb = [Evento(f"lab-smb-{i:02}", False) for i in range(1, 4)]
    smb.append(Evento("lab-smb-04", True))
    return [
        ("FTP", "Sem limite", ftp, Politica()),
        ("FTP", "Limite por conta", ftp, Politica(max_falhas_conta=3)),
        ("Web", "Sem limite", web, Politica()),
        ("Web", "Limite por conta + MFA", web, Politica(3, exigir_mfa=True)),
        ("SMB", "Limite so por conta", smb, Politica(max_falhas_conta=3)),
        ("SMB", "Correlacao entre contas", smb, Politica(3, 3)),
    ]


def main() -> None:
    print("RELATORIO DIDATICO - simulacao offline, dados sinteticos")
    print("Cenario | Politica | Permitidas | Falhas | Bloqueadas | Sucessos | Alertas")
    for servico, nome, eventos, politica in cenarios():
        r = avaliar(eventos, politica)
        print(
            f"{servico} | {nome} | {r.permitidas} | {r.falhas} | "
            f"{r.bloqueadas} | {r.sucessos} | {r.alertas}"
        )


if __name__ == "__main__":
    main()
