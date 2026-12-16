# Configuração do ambiente de laboratório

## Pré-requisitos

- Computador com suporte à virtualização e memória suficiente para duas VMs.
- VirtualBox instalado.
- Imagens oficiais de Kali Linux e Metasploitable 2.
- DVWA disponível exclusivamente no laboratório.

## Configuração proposta

1. Crie ou importe as duas máquinas virtuais no VirtualBox.
2. No Gerenciador de Redes do VirtualBox, crie uma rede host-only. Use, por exemplo, uma sub-rede 192.168.56.0/24 que não conflite com a rede do host.
3. Com as VMs desligadas, em Configurações > Rede, associe o Adaptador 1 de ambas à mesma rede host-only.
4. Desabilite adaptadores adicionais da VM vulnerável e remova regras de encaminhamento de portas. Não use modo bridge.
5. Inicialize as VMs. Anote os endereços obtidos por DHCP ou configure endereços estáticos distintos. Não é necessário configurar gateway na VM vulnerável.
6. Crie snapshots antes dos experimentos para restaurar o estado original.

## Verificações de configuração

Na VM Kali:

```bash
ip -br addr
ip route
medusa -d
medusa -M ftp -q
```

Na VM Metasploitable 2, a versão antiga de Linux pode disponibilizar:

```bash
ifconfig
netstat -tln
```

Os comandos de Medusa acima servem para listar módulos e consultar a ajuda local. Se não tiver instalado: consulte a [página do pacote oficial](https://www.kali.org/tools/medusa/) e faça o download no Kali antes de isolar o ambiente. Os nomes e opções dos módulos podem variar conforme a versão.

## Registro

| Item | Valor a registrar |
|---|---|
| Versões do VirtualBox e das VMs | A preencher após instalação |
| Endereço IP do Kali | A confirmar localmente |
| Endereço IP da VM vulnerável | A confirmar localmente |
| Adaptadores adicionais | Desativados na VM vulnerável (verificar) |
| Snapshot inicial | A criar |
| Conectividade isolada | A confirmar |

Não publicar IPs de redes reais, sessões, cookies, senhas ou informações pessoais. Este documento descreve um roteiro, não resultados observados.
