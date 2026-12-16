# Registro e evidências

## O que foi executado

- Simulação offline com eventos sintéticos de autenticação para três cenários.
- Testes automatizados dos mecanismos de limitação, MFA e correlação.
- Geração de relatório textual determinístico.

Veja a pasta `evidencias/`.

## O que está pendente

| Evidência de laboratório real | Status |
|---|---|
| Capturas do VirtualBox mostrando rede host-only | Pendente |
| Endereços e conectividade entre as VMs | Pendente |
| Listagem de módulos do Medusa no Kali | Pendente |
| Logs de autenticação FTP | Pendente |
| Evidências de autenticação web/DVWA | Pendente |
| Logs SMB/Samba | Pendente |

Quando realizar os testes nas VMs, adicione capturas próprias em `images/` e inclua data, versão do software, escopo, resultado observado e controle avaliado. Remova segredos das imagens e logs. Não substituir resultados ausentes por capturas fictícias.
