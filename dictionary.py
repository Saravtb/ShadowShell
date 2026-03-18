"""
Dictionary of common terms used in ShadowShell Academy.

Provides a simple in-memory dictionary and search helpers used by the UI.
"""

DICTIONARY_DB = {
    "Netcat": "Netcat (nc) é uma ferramenta de rede que lê e escreve dados através de conexões TCP ou UDP. Muito útil para debug, banner grabbing e criar shells reversos.",
    "Nmap": "Nmap é um scanner de rede que identifica hosts e serviços abertos, além de fazer fingerprint de versões e rodar scripts NSE.",
    "Hydra": "Hydra é uma ferramenta para realizar ataques de força bruta e de dicionário contra diversos serviços (ssh, ftp, http, etc.).",
    "Tcpdump": "Tcpdump é um sniffer de rede que captura pacotes e pode exibir conteúdo em ASCII para análise de tráfego.",
    "Telnet": "Telnet é um protocolo de terminal remoto que transmite dados em texto plano (sem criptografia). Evite em produção.",
    "FTP": "FTP (File Transfer Protocol) é um protocolo para transferência de arquivos; por padrão não criptografa credenciais.",
    "SSH": "SSH (Secure Shell) é um protocolo de gerenciamento remoto seguro que usa criptografia; preferível ao Telnet.",
    "Banner Grabbing": "Técnica de obter informações (banners) de serviços remotos para identificar versão e tecnologia do serviço.",
    "Path Traversal": "Vulnerabilidade que permite acessar arquivos fora do diretório esperado usando '..' ou sua codificação URL-escaped.",
    "RCE": "Remote Code Execution: execução de comandos arbitrários em um sistema remoto, considerada falha crítica.",
    "SQL Injection": "Injeção de SQL é um ataque onde entradas maliciosas modificam consultas ao banco de dados, permitindo vazamento ou alteração de dados.",
    "Banner": "Texto enviado por um serviço que frequentemente contém versão e informação identificadora (ex: 'SSH-2.0-OpenSSH_8.2').",
    "Wordlist": "Lista de palavras/senhas usadas em ataques de dicionário/força bruta (ex: rockyou.txt).",
    "Reverse Shell": "Uma shell onde o alvo inicia uma conexão de volta ao atacante para obter um prompt remoto interativo.",
    "Wireshark": "Wireshark é um analisador/protocol analyzer que permite inspecionar pacotes, filtrar tráfego e analisar protocolos em profundidade.",
    "Gobuster": "Gobuster é uma ferramenta de brute force para descoberta de diretórios e arquivos em servidores web (dir busting) usando wordlists.",
    "Burp Suite": "Burp Suite é uma plataforma integrada para teste de segurança de aplicações web, com proxy, scanner e ferramentas manuais.",
    "XSS": "Cross-Site Scripting: vulnerabilidade que permite injetar scripts maliciosos em páginas visitadas por outros usuários.",
    "CSRF": "Cross-Site Request Forgery: ataque que força um usuário autenticado a executar ações não desejadas em uma aplicação web.",
    "Brute Force": "Técnica de tentativa e erro para descobrir credenciais ou chaves, testando muitas possibilidades em sequência.",
    "OSINT": "Open-Source Intelligence: coleta de informações a partir de fontes públicas para suportar investigação e reconhecimento.",
    "Privilege Escalation": "Processo de obter níveis mais altos de permissão (ex: root) em um sistema após comprometê-lo.",
    "SUID": "SUID é um bit de permissão em sistemas Unix que permite que um binário execute com os privilégios do dono (usualmente root).",
    "Firewall": "Sistema de filtragem de tráfego de rede que permite/nega pacotes baseado em regras configuradas.",
    "IDS": "Intrusion Detection System: sistema que detecta padrões de ataques ou comportamento anômalo em rede/sistema.",
    "CVE": "Common Vulnerabilities and Exposures: identificador público para vulnerabilidades conhecidas.",
    "Exploit": "Código ou técnica que tira vantagem de uma vulnerabilidade para executar ações não autorizadas.",
    "Metasploit": "Metasploit é um framework para desenvolvimento e execução de exploits e payloads em ambientes de teste.",
    "John": "(the Ripper): Ferramenta de quebra de senhas (offline) que suporta diversos algoritmos de hash e modos de cracking (como dictionary e brute-force).",
    "Sqlmap": "Ferramenta automatizada para detectar e explorar vulnerabilidades de SQL Injection de forma eficiente.",
    "Searchsploit": "Uma cópia local do banco de dados do Exploit-DB, permitindo pesquisar por exploits e vulnerabilidades (CVE) diretamente do terminal.",
    "Nikto": "Scanner de vulnerabilidades para servidores web, focado em encontrar arquivos perigosos, configurações incorretas e versões desatualizadas (relacionado a banner grabbing).",
    "Responder": "Ferramenta usada em redes locais para envenenar protocolos (como LLMNR e NBT-NS) e capturar hashes de credenciais, frequentemente usado para OSINT interna e movimentação lateral.",
    "DNS (Domain Name System)": "O catálogo de endereços da internet, que traduz nomes de domínio (ex: exemplo.com) para endereços IP. Ferramentas como nslookup ou dig são usadas para consultas.",
    "ARP (Address Resolution Protocol)": "Protocolo usado para mapear endereços IP para endereços MAC (físicos) em uma rede local. Ataques como ARP Spoofing são possíveis devido à sua falta de segurança.",
    "Proxy": "Um intermediário que encaminha requisições entre um cliente e um servidor. Burp Suite atua como um proxy para inspecionar tráfego web.",
    "Enumeração": "Fase crucial em um pentest (após o reconhecimento com ferramentas como Nmap) onde se extrai informações detalhadas de serviços, como usuários, compartilhamentos, etc.",
    "Payload": "O código malicioso que é executado em um sistema alvo após um exploit ser bem-sucedido (ex: um reverse shell). O Metasploit tem uma vasta coleção.",
    "Buffer Overflow": "Vulnerabilidade clássica onde um programa escreve mais dados em um buffer do que ele suporta, podendo corromper a memória e levar a RCE.",
    "Fuzzing": "Técnica de teste que envolve enviar grandes quantidades de dados aleatórios ou malformados a um programa para causar falhas ou comportamentos inesperados, que podem revelar vulnerabilidades.",
    "Phishing": "Ataque de engenharia social para enganar usuários e fazê-los revelar credenciais ou informações sensíveis. Relaciona-se a OSINT para coletar informações sobre o alvo.",
    "MITM (Man-In-The-Middle)": "Ataque onde o atacante se posiciona entre a comunicação de duas partes, podendo interceptar ou modificar o tráfego (ex: usando ARP Spoofing ou configurando um proxy malicioso).",
    "Pivoting": "Técnica usada após comprometer uma máquina (usando RCE ou reverse shell) para usá-la como cabeça de ponte e atacar outras máquinas em redes internas inacessíveis inicialmente.",

}


def get_definition(term: str) -> str | None:
    """Retorna a definição exata para `term` ou None se não existir."""
    if not term:
        return None
    return DICTIONARY_DB.get(term)


def search_terms(query: str) -> list[str]:
    """Retorna uma lista de termos cujo nome ou definição contém `query` (case-insensitive).

    Se `query` estiver vazio, retorna todos os termos (ordenados).
    """
    q = (query or "").strip().lower()
    keys = sorted(DICTIONARY_DB.keys())
    if not q:
        return keys
    res = [k for k in keys if q in k.lower() or q in (DICTIONARY_DB.get(k, "") or "").lower()]
    return res
