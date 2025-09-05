#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema de Impressão Automática com Interface Gráfica - Fernando Lanches
Conecta automaticamente com impressora via USB ou WiFi e imprime pedidos de delivery
"""

import os
import sys
import time
import threading
from datetime import datetime
from tkinter import *
from tkinter import ttk, messagebox, scrolledtext
from tkinter.font import Font

try:
    import cups
    CUPS_AVAILABLE = True
except ImportError:
    CUPS_AVAILABLE = False

class ImpressoraDeliveryGUI:
    def __init__(self, root):
        self.root = root
        self.impressora_conectada = None
        self.tipo_conexao = None
        self.impressoras_disponiveis = []
        
        self.setup_gui()
        self.detectar_impressoras_automatico()
        
    def setup_gui(self):
        """Configura a interface gráfica"""
        self.root.title("🍔 Fernando Lanches - Sistema de Impressão Automática")
        self.root.geometry("800x700")
        self.root.configure(bg='#f0f0f0')
        
        # Configurar fonte
        self.font_title = Font(family="Arial", size=16, weight="bold")
        self.font_normal = Font(family="Arial", size=10)
        self.font_small = Font(family="Arial", size=9)
        
        # Frame principal
        main_frame = Frame(self.root, bg='#f0f0f0', padx=20, pady=20)
        main_frame.pack(fill=BOTH, expand=True)
        
        # Título
        title_label = Label(main_frame, text="🍔 FERNANDO LANCHES", 
                           font=self.font_title, bg='#f0f0f0', fg='#2c3e50')
        title_label.pack(pady=(0, 5))
        
        subtitle_label = Label(main_frame, text="Sistema de Impressão Automática de Delivery", 
                              font=self.font_normal, bg='#f0f0f0', fg='#7f8c8d')
        subtitle_label.pack(pady=(0, 20))
        
        # Frame de status da impressora
        printer_frame = LabelFrame(main_frame, text="📱 Status da Impressora", 
                                  font=self.font_normal, bg='#f0f0f0', fg='#2c3e50')
        printer_frame.pack(fill=X, pady=(0, 15))
        
        # Status da conexão
        self.status_label = Label(printer_frame, text="🔍 Procurando impressoras...", 
                                 font=self.font_normal, bg='#f0f0f0', fg='#e67e22')
        self.status_label.pack(pady=10)
        
        # Combobox para seleção de impressora
        printer_select_frame = Frame(printer_frame, bg='#f0f0f0')
        printer_select_frame.pack(fill=X, padx=10, pady=(0, 10))
        
        Label(printer_select_frame, text="Impressora:", font=self.font_normal, 
              bg='#f0f0f0').pack(side=LEFT)
        
        self.printer_combo = ttk.Combobox(printer_select_frame, font=self.font_normal, 
                                         state="readonly", width=40)
        self.printer_combo.pack(side=LEFT, padx=(10, 0), fill=X, expand=True)
        self.printer_combo.bind('<<ComboboxSelected>>', self.on_printer_selected)
        
        # Botão para atualizar impressoras
        refresh_btn = Button(printer_select_frame, text="🔄 Atualizar", 
                           font=self.font_small, command=self.detectar_impressoras_automatico,
                           bg='#3498db', fg='white', relief=FLAT, padx=10)
        refresh_btn.pack(side=RIGHT, padx=(10, 0))
        
        # Frame do pedido
        order_frame = LabelFrame(main_frame, text="📋 Pedido de Delivery", 
                                font=self.font_normal, bg='#f0f0f0', fg='#2c3e50')
        order_frame.pack(fill=BOTH, expand=True, pady=(0, 15))
        
        # Área de texto para o pedido
        self.order_text = scrolledtext.ScrolledText(order_frame, height=15, 
                                                   font=Font(family="Courier", size=9),
                                                   bg='white', fg='#2c3e50')
        self.order_text.pack(fill=BOTH, expand=True, padx=10, pady=10)
        
        # Frame de botões
        button_frame = Frame(main_frame, bg='#f0f0f0')
        button_frame.pack(fill=X, pady=(0, 10))
        
        # Botão gerar pedido
        generate_btn = Button(button_frame, text="📝 Gerar Pedido de Teste", 
                            font=self.font_normal, command=self.gerar_pedido_gui,
                            bg='#27ae60', fg='white', relief=FLAT, padx=20, pady=8)
        generate_btn.pack(side=LEFT, padx=(0, 10))
        
        # Botão imprimir
        self.print_btn = Button(button_frame, text="🖨️ Imprimir Pedido", 
                               font=self.font_normal, command=self.imprimir_pedido_gui,
                               bg='#e74c3c', fg='white', relief=FLAT, padx=20, pady=8,
                               state=DISABLED)
        self.print_btn.pack(side=LEFT, padx=(0, 10))
        
        # Botão limpar
        clear_btn = Button(button_frame, text="🗑️ Limpar", 
                          font=self.font_normal, command=self.limpar_pedido,
                          bg='#95a5a6', fg='white', relief=FLAT, padx=20, pady=8)
        clear_btn.pack(side=LEFT)
        
        # Frame de informações
        info_frame = Frame(main_frame, bg='#f0f0f0')
        info_frame.pack(fill=X)
        
        info_text = "💡 Dica: Certifique-se de que sua impressora está ligada e conectada antes de imprimir."
        info_label = Label(info_frame, text=info_text, font=self.font_small, 
                          bg='#f0f0f0', fg='#7f8c8d', wraplength=750)
        info_label.pack()
        
        # Gerar pedido inicial
        self.gerar_pedido_gui()
        
    def detectar_impressoras_automatico(self):
        """Detecta impressoras em thread separada para não travar a GUI"""
        self.status_label.config(text="🔍 Procurando impressoras...", fg='#e67e22')
        self.printer_combo.config(state=DISABLED)
        
        # Executar em thread separada
        thread = threading.Thread(target=self._detectar_impressoras_thread)
        thread.daemon = True
        thread.start()
        
    def _detectar_impressoras_thread(self):
        """Thread para detectar impressoras"""
        impressoras = self.detectar_impressoras()
        
        # Atualizar GUI na thread principal
        self.root.after(0, self._atualizar_lista_impressoras, impressoras)
        
    def _atualizar_lista_impressoras(self, impressoras):
        """Atualiza a lista de impressoras na GUI"""
        self.impressoras_disponiveis = impressoras
        
        # Limpar combobox
        self.printer_combo['values'] = ()
        
        if impressoras:
            # Adicionar impressoras ao combobox
            nomes_impressoras = [f"{imp['nome']} ({imp['tipo']})" for imp in impressoras]
            self.printer_combo['values'] = nomes_impressoras
            self.printer_combo.current(0)
            
            # Conectar com a primeira impressora
            self.impressora_conectada = impressoras[0]['nome']
            self.tipo_conexao = impressoras[0]['tipo']
            
            self.status_label.config(text=f"✅ Conectado: {self.impressora_conectada}", fg='#27ae60')
            self.print_btn.config(state=NORMAL)
        else:
            self.status_label.config(text="❌ Nenhuma impressora encontrada", fg='#e74c3c')
            self.print_btn.config(state=DISABLED)
            messagebox.showwarning("Aviso", 
                                 "Nenhuma impressora encontrada!\n\n" +
                                 "Verifique se:\n" +
                                 "• A impressora está ligada\n" +
                                 "• A conexão USB ou WiFi está funcionando\n" +
                                 "• Os drivers estão instalados")
        
        self.printer_combo.config(state="readonly")
        
    def on_printer_selected(self, event):
        """Callback quando uma impressora é selecionada"""
        selection = self.printer_combo.current()
        if selection >= 0 and selection < len(self.impressoras_disponiveis):
            impressora = self.impressoras_disponiveis[selection]
            self.impressora_conectada = impressora['nome']
            self.tipo_conexao = impressora['tipo']
            self.status_label.config(text=f"✅ Conectado: {self.impressora_conectada}", fg='#27ae60')
            self.print_btn.config(state=NORMAL)
        
    def detectar_impressoras(self):
        """Detecta impressoras disponíveis no sistema"""
        impressoras = []
        
        if CUPS_AVAILABLE:
            # macOS/Linux - usando CUPS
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
                    result = os.popen('lpstat -p 2>/dev/null').read()
                    lines = result.strip().split('\n')
                    for line in lines:
                        if 'printer' in line and line.strip():
                            parts = line.split()
                            if len(parts) >= 2:
                                nome = parts[1]
                                impressoras.append({
                                    'nome': nome,
                                    'tipo': 'Sistema',
                                    'status': 'Detectada'
                                })
                elif sys.platform.startswith('linux'):
                    result = os.popen('lpstat -p 2>/dev/null').read()
                    lines = result.strip().split('\n')
                    for line in lines:
                        if 'printer' in line and line.strip():
                            parts = line.split()
                            if len(parts) >= 2:
                                nome = parts[1]
                                impressoras.append({
                                    'nome': nome,
                                    'tipo': 'Sistema',
                                    'status': 'Detectada'
                                })
            except Exception as e:
                print(f"Erro ao usar comando do sistema: {e}")
                
        return impressoras
    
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
    
    def gerar_pedido_gui(self):
        """Gera pedido e exibe na GUI"""
        pedido = self.gerar_pedido_teste()
        self.order_text.delete(1.0, END)
        self.order_text.insert(1.0, pedido)
        
    def limpar_pedido(self):
        """Limpa o texto do pedido"""
        self.order_text.delete(1.0, END)
        
    def imprimir_pedido_gui(self):
        """Imprime o pedido via GUI"""
        if not self.impressora_conectada:
            messagebox.showerror("Erro", "Nenhuma impressora conectada!")
            return
            
        conteudo = self.order_text.get(1.0, END).strip()
        if not conteudo:
            messagebox.showwarning("Aviso", "Não há conteúdo para imprimir!")
            return
            
        # Confirmar impressão
        resposta = messagebox.askyesno("Confirmar Impressão", 
                                     f"Deseja imprimir o pedido na impressora:\n{self.impressora_conectada}?")
        if not resposta:
            return
            
        # Executar impressão em thread separada
        self.print_btn.config(state=DISABLED, text="🖨️ Imprimindo...")
        thread = threading.Thread(target=self._imprimir_thread, args=(conteudo,))
        thread.daemon = True
        thread.start()
        
    def _imprimir_thread(self, conteudo):
        """Thread para impressão"""
        sucesso = self.imprimir_pedido(conteudo)
        
        # Atualizar GUI na thread principal
        self.root.after(0, self._finalizar_impressao, sucesso)
        
    def _finalizar_impressao(self, sucesso):
        """Finaliza o processo de impressão na GUI"""
        self.print_btn.config(state=NORMAL, text="🖨️ Imprimir Pedido")
        
        if sucesso:
            messagebox.showinfo("Sucesso", "Pedido enviado para impressão com sucesso!")
        else:
            messagebox.showerror("Erro", "Falha ao imprimir o pedido.\nVerifique a conexão com a impressora.")
    
    def imprimir_pedido(self, conteudo):
        """Imprime o pedido na impressora conectada"""
        try:
            if CUPS_AVAILABLE and self.tipo_conexao == 'CUPS':
                # Impressão via CUPS
                import tempfile
                with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as f:
                    f.write(conteudo)
                    temp_file = f.name
                
                conn = cups.Connection()
                conn.printFile(self.impressora_conectada, temp_file, "Pedido Delivery", {})
                os.unlink(temp_file)
                
            else:
                # Fallback - usar comando lp
                import tempfile
                with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as f:
                    f.write(conteudo)
                    temp_file = f.name
                
                if sys.platform.startswith('darwin') or sys.platform.startswith('linux'):
                    result = os.system(f'lp -d "{self.impressora_conectada}" "{temp_file}" 2>/dev/null')
                    if result != 0:
                        raise Exception("Comando lp falhou")
                else:
                    # Windows fallback
                    os.system(f'type "{temp_file}" > PRN')
                    
                os.unlink(temp_file)
            
            return True
            
        except Exception as e:
            print(f"Erro ao imprimir: {e}")
            
            # Método alternativo - salvar arquivo
            try:
                nome_arquivo = f"pedido_delivery_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                with open(nome_arquivo, 'w', encoding='utf-8') as f:
                    f.write(conteudo)
                
                messagebox.showinfo("Arquivo Salvo", 
                                   f"Não foi possível imprimir diretamente.\n" +
                                   f"Pedido salvo em: {nome_arquivo}\n\n" +
                                   f"Para imprimir manualmente:\n" +
                                   f"• Abra o arquivo\n" +
                                   f"• Use Cmd+P para imprimir")
                
                return True
                
            except Exception as e2:
                print(f"Erro ao salvar arquivo: {e2}")
                return False

def main():
    """Função principal"""
    root = Tk()
    app = ImpressoraDeliveryGUI(root)
    
    # Centralizar janela
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
    y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
    root.geometry(f"+{x}+{y}")
    
    root.mainloop()

if __name__ == "__main__":
    main()