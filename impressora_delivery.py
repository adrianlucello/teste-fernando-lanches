#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para impressão automática de pedidos de delivery
Conecta automaticamente com impressora via USB ou WiFi
"""

import os
import sys
import time
from datetime import datetime
try:
    import win32print
    import win32api
    WINDOWS = True
except ImportError:
    WINDOWS = False

try:
    import cups
    CUPS_AVAILABLE = True
except ImportError:
    CUPS_AVAILABLE = False

class ImpressoraDelivery:
    def __init__(self):
        self.impressora_conectada = None
        self.tipo_conexao = None
        
    def detectar_impressoras(self):
        """Detecta impressoras disponíveis no sistema"""
        impressoras = []
        
        if WINDOWS:
            # Windows - usando win32print
            try:
                impressoras_win = win32print.EnumPrinters(2)
                for impressora in impressoras_win:
                    impressoras.append({
                        'nome': impressora[2],
                        'tipo': 'Windows',
                        'status': 'Disponível'
                    })
            except Exception as e:
                print(f"Erro ao detectar impressoras Windows: {e}")
                
        elif CUPS_AVAILABLE:
            # Linux/macOS - usando CUPS
            try:
                conn = cups.Connection()
                impressoras_cups = conn.getPrinters()
                for nome, info in impressoras_cups.items():
                    impressoras.append({
                        'nome': nome,
                        'tipo': 'CUPS',
                        'status': info.get('printer-state-message', 'Disponível'),
                        'uri': info.get('device-uri', '')
                    })
            except Exception as e:
                print(f"Erro ao detectar impressoras CUPS: {e}")
        
        # Fallback - usar comando do sistema
        if not impressoras:
            try:
                if sys.platform.startswith('darwin'):  # macOS
                    result = os.popen('lpstat -p').read()
                    lines = result.strip().split('\n')
                    for line in lines:
                        if 'printer' in line:
                            nome = line.split()[1]
                            impressoras.append({
                                'nome': nome,
                                'tipo': 'Sistema',
                                'status': 'Detectada'
                            })
                elif sys.platform.startswith('linux'):
                    result = os.popen('lpstat -p').read()
                    lines = result.strip().split('\n')
                    for line in lines:
                        if 'printer' in line:
                            nome = line.split()[1]
                            impressoras.append({
                                'nome': nome,
                                'tipo': 'Sistema',
                                'status': 'Detectada'
                            })
            except Exception as e:
                print(f"Erro ao usar comando do sistema: {e}")
                
        return impressoras
    
    def conectar_impressora(self):
        """Conecta automaticamente com a primeira impressora disponível"""
        print("🔍 Procurando impressoras disponíveis...")
        impressoras = self.detectar_impressoras()
        
        if not impressoras:
            print("❌ Nenhuma impressora encontrada!")
            print("\n💡 Dicas:")
            print("   - Verifique se a impressora está ligada")
            print("   - Verifique a conexão USB ou WiFi")
            print("   - Instale os drivers necessários")
            return False
            
        print(f"\n📋 Impressoras encontradas: {len(impressoras)}")
        for i, impressora in enumerate(impressoras, 1):
            print(f"   {i}. {impressora['nome']} ({impressora['tipo']}) - {impressora['status']}")
            
        # Conecta com a primeira impressora disponível
        self.impressora_conectada = impressoras[0]['nome']
        self.tipo_conexao = impressoras[0]['tipo']
        
        print(f"\n✅ Conectado com: {self.impressora_conectada}")
        return True
    
    def gerar_pedido_teste(self):
        """Gera um pedido de delivery de teste"""
        agora = datetime.now()
        
        pedido = f"""
╔══════════════════════════════════════╗
║           FERNANDO LANCHES           ║
║         Delivery Express             ║
╚══════════════════════════════════════╝

PEDIDO #001234
Data: {agora.strftime('%d/%m/%Y')}
Hora: {agora.strftime('%H:%M:%S')}

──────────────────────────────────────
CLIENTE:
Nome: João Silva
Telefone: (11) 99999-9999
Endereço: Rua das Flores, 123
         Bairro Centro
         São Paulo - SP
         CEP: 01234-567
──────────────────────────────────────

ITENS DO PEDIDO:

1x Hambúrguer Especial............R$ 25,00
   + Bacon extra
   + Queijo cheddar
   - Sem cebola

2x Batata Frita Grande............R$ 18,00

1x Refrigerante 2L................R$ 8,00
   Coca-Cola

1x Sorvete de Chocolate...........R$ 12,00

──────────────────────────────────────
SUBTOTAL:                     R$ 63,00
TAXA DE ENTREGA:              R$ 5,00
TOTAL:                        R$ 68,00
──────────────────────────────────────

FORMA DE PAGAMENTO: PIX
STATUS: CONFIRMADO

TEMPO ESTIMADO: 30-45 minutos

──────────────────────────────────────
OBSERVAÇÕES:
- Entregar no portão
- Troco para R$ 100,00
- Cliente preferencial

──────────────────────────────────────
FERNANDO LANCHES
Telefone: (11) 1234-5678
WhatsApp: (11) 91234-5678

Obrigado pela preferência! 🍔🍟
──────────────────────────────────────

"""
        return pedido
    
    def imprimir_pedido(self, conteudo):
        """Imprime o pedido na impressora conectada"""
        if not self.impressora_conectada:
            print("❌ Nenhuma impressora conectada!")
            return False
            
        print(f"\n🖨️  Imprimindo pedido na impressora: {self.impressora_conectada}")
        
        try:
            if WINDOWS and self.tipo_conexao == 'Windows':
                # Impressão no Windows
                import tempfile
                with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as f:
                    f.write(conteudo)
                    temp_file = f.name
                
                win32api.ShellExecute(0, "print", temp_file, None, ".", 0)
                os.unlink(temp_file)
                
            elif CUPS_AVAILABLE and self.tipo_conexao == 'CUPS':
                # Impressão via CUPS
                import tempfile
                with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as f:
                    f.write(conteudo)
                    temp_file = f.name
                
                conn = cups.Connection()
                conn.printFile(self.impressora_conectada, temp_file, "Pedido Delivery", {})
                os.unlink(temp_file)
                
            else:
                # Fallback - usar comando lp/lpr
                import tempfile
                with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as f:
                    f.write(conteudo)
                    temp_file = f.name
                
                if sys.platform.startswith('darwin') or sys.platform.startswith('linux'):
                    os.system(f'lp -d "{self.impressora_conectada}" "{temp_file}"')
                else:
                    # Windows sem win32print
                    os.system(f'type "{temp_file}" > PRN')
                    
                os.unlink(temp_file)
            
            print("✅ Pedido enviado para impressão com sucesso!")
            return True
            
        except Exception as e:
            print(f"❌ Erro ao imprimir: {e}")
            print("\n💡 Tentando método alternativo...")
            
            # Método alternativo - salvar arquivo e mostrar instruções
            try:
                nome_arquivo = f"pedido_delivery_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                with open(nome_arquivo, 'w', encoding='utf-8') as f:
                    f.write(conteudo)
                
                print(f"📄 Pedido salvo em: {nome_arquivo}")
                print("\n📋 Para imprimir manualmente:")
                print(f"   - Abra o arquivo: {nome_arquivo}")
                print("   - Use Ctrl+P para imprimir")
                print(f"   - Ou execute: lp {nome_arquivo}")
                
                return True
                
            except Exception as e2:
                print(f"❌ Erro ao salvar arquivo: {e2}")
                return False
    
    def executar_impressao_automatica(self):
        """Executa o processo completo de impressão automática"""
        print("🚀 Iniciando sistema de impressão automática...")
        print("═" * 50)
        
        # Conecta com impressora
        if not self.conectar_impressora():
            return False
            
        # Gera pedido de teste
        print("\n📝 Gerando pedido de teste...")
        pedido = self.gerar_pedido_teste()
        
        # Mostra preview do pedido
        print("\n👀 Preview do pedido:")
        print("─" * 40)
        print(pedido[:500] + "..." if len(pedido) > 500 else pedido)
        print("─" * 40)
        
        # Confirma impressão
        resposta = input("\n❓ Deseja imprimir este pedido? (s/n): ").lower().strip()
        if resposta not in ['s', 'sim', 'y', 'yes']:
            print("❌ Impressão cancelada pelo usuário.")
            return False
            
        # Imprime o pedido
        sucesso = self.imprimir_pedido(pedido)
        
        if sucesso:
            print("\n🎉 Processo concluído com sucesso!")
            print("═" * 50)
        else:
            print("\n❌ Falha no processo de impressão.")
            print("═" * 50)
            
        return sucesso

def main():
    """Função principal"""
    print("🍔 SISTEMA DE IMPRESSÃO AUTOMÁTICA - FERNANDO LANCHES")
    print("═" * 60)
    
    impressora = ImpressoraDelivery()
    
    try:
        impressora.executar_impressao_automatica()
    except KeyboardInterrupt:
        print("\n\n⏹️  Processo interrompido pelo usuário.")
    except Exception as e:
        print(f"\n❌ Erro inesperado: {e}")
        print("\n🔧 Verifique:")
        print("   - Conexão com a impressora")
        print("   - Drivers instalados")
        print("   - Permissões do sistema")

if __name__ == "__main__":
    main()