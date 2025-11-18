# control-gree

Uma ferramenta em Python para controlar aparelhos de ar-condicionado Gree via rede (ou outro método, dependendo da implementação).

---

## 🚀 Visão geral

Este projeto contém um script chamado `controle.py` que permite enviar comandos para unidades **Gree** (ar-condicionado) utilizando programação em Python. É ideal para automação residencial, integração com outros sistemas ou para uso pessoal.

---

## 📦 Funcionalidades

- Descoberta de dispositivos Gree na rede (se implementado no `controle.py`)  
- Envio de comandos como ligar, desligar, mudar temperatura, modo de operação, entre outros  
- Possível integração com sistemas de automação (Home Assistant, scripts personalizados, etc)  
- Registro básico de estado / log (se estiver no código)  

---

## 🛠️ Pré-requisitos

- Python 3.x  
- Bibliotecas necessárias (dependendo do código): `socket`, `json`, `time` (exemplo — ajuste conforme seu arquivo)  
- Acesso à rede local onde o ar-condicionado Gree está conectado  

---

## 📥 Instalação

1. Clone o repositório:  
   ```bash
   git clone https://github.com/byKoro/control-gree-.git
   cd control-gree-

## 🧊 Como usar

- Baixe o app da gree+ e conecte ele ao wi-fi, lá mostrará o ip e o mac.
- Substitua as variáveis IP_DO_AR e MAC_DO_AR pelo seu ip e mac respectivamente.
- Execute o controle.py no diretório do arquivo.
  ```
  python controle.py
