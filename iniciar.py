#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de Inicialização - Fernando Lanches
Escolha entre versão terminal ou interface gráfica
"""

import sys
import os

def main():
    print("🍔 FERNANDO LANCHES - Sistema de Impressão Automática")
    print("═" * 60)
    print()
    print("Escolha o modo de execução:")
    print("1. Interface Gráfica (Recomendado) 🖥️")
    print("2. Terminal/Console 💻")
    print("3. Sair ❌")
    print()
    
    while True:
        try:
            escolha = input("Digite sua escolha (1-3): ").strip()
            
            if escolha == '1':
                print("\n🚀 Iniciando interface gráfica...")
                try:
                    import impressora_delivery_gui
                    impressora_delivery_gui.main()
                except ImportError as e:
                    print(f"❌ Erro ao importar interface gráfica: {e}")
                    print("💡 Certifique-se de que o arquivo impressora_delivery_gui.py existe")
                except Exception as e:
                    print(f"❌ Erro ao executar interface gráfica: {e}")
                break
                
            elif escolha == '2':
                print("\n🚀 Iniciando versão terminal...")
                try:
                    import impressora_delivery
                    impressora_delivery.main()
                except ImportError as e:
                    print(f"❌ Erro ao importar versão terminal: {e}")
                    print("💡 Certifique-se de que o arquivo impressora_delivery.py existe")
                except Exception as e:
                    print(f"❌ Erro ao executar versão terminal: {e}")
                break
                
            elif escolha == '3':
                print("\n👋 Até logo!")
                break
                
            else:
                print("❌ Opção inválida! Digite 1, 2 ou 3.")
                
        except KeyboardInterrupt:
            print("\n\n⏹️  Programa interrompido pelo usuário.")
            break
        except Exception as e:
            print(f"❌ Erro inesperado: {e}")
            break

if __name__ == "__main__":
    main()