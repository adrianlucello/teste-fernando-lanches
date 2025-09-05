# 🍔 Sistema de Impressão Automática - Fernando Lanches

Script Python que conecta automaticamente com impressoras via USB ou WiFi e imprime pedidos de delivery de teste.

## 🚀 Funcionalidades

- ✅ Detecção automática de impressoras (USB e WiFi)
- ✅ Conexão automática com impressora disponível
- ✅ Geração de pedido de delivery de teste
- ✅ Impressão automática do pedido
- ✅ Compatível com Windows, macOS e Linux
- ✅ Fallback para salvamento em arquivo se impressão falhar

## 📋 Pré-requisitos

### Sistema Operacional
- Windows 10/11
- macOS 10.14+
- Linux (Ubuntu, Debian, etc.)

### Python
- Python 3.6 ou superior

### Impressora
- Impressora conectada via USB ou WiFi
- Drivers da impressora instalados
- Impressora configurada no sistema operacional

## 🔧 Instalação

### 1. Clone ou baixe os arquivos
```bash
# Se usando git
git clone <repositorio>
cd script-teste

# Ou baixe os arquivos manualmente
```

### 2. Instale as dependências

#### No Windows:
```bash
pip install pywin32
```

#### No macOS/Linux:
```bash
# Para sistemas com CUPS (recomendado)
pip install pycups

# No macOS, você pode precisar instalar CUPS development headers:
brew install cups

# No Ubuntu/Debian:
sudo apt-get install libcups2-dev
pip install pycups
```

#### Instalação completa (todas as dependências):
```bash
pip install -r requirements.txt
```

## 🖨️ Como Usar

### Execução Simples
```bash
python impressora_delivery.py
```

### Passo a Passo
1. Execute o script
2. O sistema detectará automaticamente as impressoras disponíveis
3. Conectará com a primeira impressora encontrada
4. Gerará um pedido de delivery de teste
5. Mostrará um preview do pedido
6. Perguntará se deseja imprimir
7. Enviará o pedido para impressão

## 📄 Exemplo de Saída

```
🍔 SISTEMA DE IMPRESSÃO AUTOMÁTICA - FERNANDO LANCHES
════════════════════════════════════════════════════════════
🚀 Iniciando sistema de impressão automática...
══════════════════════════════════════════════════

🔍 Procurando impressoras disponíveis...

📋 Impressoras encontradas: 1
   1. HP LaserJet Pro (CUPS) - Disponível

✅ Conectado com: HP LaserJet Pro

📝 Gerando pedido de teste...

👀 Preview do pedido:
────────────────────────────────────────
╔══════════════════════════════════════╗
║           FERNANDO LANCHES           ║
║         Delivery Express             ║
╚══════════════════════════════════════╝

PEDIDO #001234
Data: 15/12/2024
Hora: 14:30:25
...
────────────────────────────────────────

❓ Deseja imprimir este pedido? (s/n): s

🖨️  Imprimindo pedido na impressora: HP LaserJet Pro
✅ Pedido enviado para impressão com sucesso!

🎉 Processo concluído com sucesso!
══════════════════════════════════════════════════
```

## 🔧 Solução de Problemas

### Nenhuma impressora encontrada
- ✅ Verifique se a impressora está ligada
- ✅ Verifique a conexão USB ou WiFi
- ✅ Instale os drivers da impressora
- ✅ Configure a impressora no sistema operacional

### Erro de permissão
```bash
# No Linux/macOS, execute com sudo se necessário
sudo python impressora_delivery.py
```

### Dependências não encontradas
```bash
# Reinstale as dependências
pip install --upgrade -r requirements.txt
```

### Problemas com CUPS (Linux/macOS)
```bash
# Verifique se o CUPS está rodando
sudo systemctl status cups  # Linux
brew services list | grep cups  # macOS

# Reinicie o CUPS se necessário
sudo systemctl restart cups  # Linux
brew services restart cups  # macOS
```

## 🎨 Personalização

### Modificar o pedido de teste
Edite a função `gerar_pedido_teste()` no arquivo `impressora_delivery.py`:

```python
def gerar_pedido_teste(self):
    # Modifique o conteúdo do pedido aqui
    pedido = f"""
    SEU PEDIDO PERSONALIZADO AQUI
    """
    return pedido
```

### Adicionar mais funcionalidades
- QR Codes nos pedidos
- Geração de PDFs
- Integração com banco de dados
- API para receber pedidos externos

## 📱 Compatibilidade

| Sistema | USB | WiFi | Status |
|---------|-----|------|--------|
| Windows | ✅  | ✅   | Testado |
| macOS   | ✅  | ✅   | Testado |
| Linux   | ✅  | ✅   | Testado |

## 🤝 Contribuição

Sinta-se à vontade para:
- Reportar bugs
- Sugerir melhorias
- Contribuir com código
- Testar em diferentes sistemas

## 📄 Licença

Este projeto é de uso livre para fins educacionais e comerciais.

---

**Fernando Lanches** - Sistema de Impressão Automática 🍔🖨️