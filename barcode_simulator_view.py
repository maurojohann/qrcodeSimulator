import tkinter as tk
from tkinter import ttk, messagebox
import time
import threading
from pynput.keyboard import Controller, Key

class EmuladorDigitacaoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Emulador de Digitação")
        self.root.geometry("500x350")
        self.root.resizable(False, False)
        
        # Variáveis
        self.texto_para_digitar = tk.StringVar()
        self.tempo_espera = tk.IntVar(value=4)
        self.contador = None
        self.contagem_ativa = False
        
        # Configuração da interface
        self.criar_widgets()
        
        # Controlador de teclado
        self.keyboard_controller = Controller()
    
    def criar_widgets(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Título
        titulo = ttk.Label(main_frame, text="Emulador de Digitação", font=("Helvetica", 16, "bold"))
        titulo.pack(pady=(0, 20))
        
        # Frame para entrada de texto
        frame_entrada = ttk.LabelFrame(main_frame, text="Entrada de Dados")
        frame_entrada.pack(fill=tk.X, pady=10)
        
        # Campo de texto
        ttk.Label(frame_entrada, text="Digite o código de barras:").pack(anchor=tk.W, pady=(10, 5), padx=10)
        entrada_texto = ttk.Entry(frame_entrada, textvariable=self.texto_para_digitar, width=50)
        entrada_texto.pack(pady=(0, 10), padx=10, fill=tk.X)
        entrada_texto.focus()
        
        # Frame para configurações
        frame_config = ttk.LabelFrame(main_frame, text="Configurações")
        frame_config.pack(fill=tk.X, pady=10)
        
        # Tempo de espera
        frame_tempo = ttk.Frame(frame_config)
        frame_tempo.pack(fill=tk.X, pady=10, padx=10)
        
        ttk.Label(frame_tempo, text="Tempo de espera (segundos):").pack(side=tk.LEFT, padx=(0, 10))
        ttk.Spinbox(frame_tempo, from_=1, to=10, textvariable=self.tempo_espera, width=5).pack(side=tk.LEFT)
        
        # Frame para controles
        frame_controles = ttk.Frame(main_frame)
        frame_controles.pack(fill=tk.X, pady=20)
        
        # Contador
        self.lbl_contador = ttk.Label(frame_controles, text="", font=("Helvetica", 12))
        self.lbl_contador.pack(side=tk.LEFT, padx=10)
        
        # Botões
        self.btn_iniciar = ttk.Button(frame_controles, text="Iniciar", command=self.iniciar_emulacao)
        self.btn_iniciar.pack(side=tk.RIGHT, padx=5)
        
        self.btn_cancelar = ttk.Button(frame_controles, text="Cancelar", command=self.cancelar_contagem, state=tk.DISABLED)
        self.btn_cancelar.pack(side=tk.RIGHT, padx=5)
        
        # Status
        self.lbl_status = ttk.Label(main_frame, text="Pronto para iniciar", font=("Helvetica", 10, "italic"))
        self.lbl_status.pack(pady=10)
        
        # Instruções
        texto_instrucoes = (
            "Instruções:\n"
            "1. Digite o código de barras no campo acima\n"
            "2. Defina o tempo de espera desejado\n"
            "3. Clique em 'Iniciar' e posicione o cursor no local onde deseja digitar\n"
            "4. Após a contagem regressiva, o texto será digitado automaticamente"
        )
        instrucoes = ttk.Label(main_frame, text=texto_instrucoes, justify=tk.LEFT)
        instrucoes.pack(anchor=tk.W, pady=10)
    
    def iniciar_emulacao(self):
        # Verifica se há texto para digitar
        texto = self.texto_para_digitar.get().strip()
        if not texto:
            messagebox.showwarning("Aviso", "Por favor, digite um texto para emular.")
            return
        
        # Desabilita o botão de iniciar e habilita o de cancelar
        self.btn_iniciar.config(state=tk.DISABLED)
        self.btn_cancelar.config(state=tk.NORMAL)
        self.contagem_ativa = True
        
        # Inicia a contagem regressiva em uma thread separada
        threading.Thread(target=self.contagem_regressiva, daemon=True).start()
    
    def contagem_regressiva(self):
        tempo = self.tempo_espera.get()
        self.lbl_status.config(text="Preparando para digitar...")
        
        for i in range(tempo, 0, -1):
            if not self.contagem_ativa:
                return
            
            self.lbl_contador.config(text=f"Iniciando em: {i} segundos")
            time.sleep(1)
        
        if self.contagem_ativa:
            self.lbl_contador.config(text="Digitando...")
            self.lbl_status.config(text="Emulando digitação...")
            
            # Executa a emulação de digitação
            texto = self.texto_para_digitar.get()
            self.emular_digitacao(texto)
            
            # Atualiza a interface após a conclusão
            self.lbl_contador.config(text="")
            self.lbl_status.config(text="Digitação concluída!")
        
        # Restaura o estado dos botões
        self.contagem_ativa = False
        self.btn_iniciar.config(state=tk.NORMAL)
        self.btn_cancelar.config(state=tk.DISABLED)
    
    def emular_digitacao(self, texto):
        # Digitar o texto caractere por caractere
        for char in texto:
            if not self.contagem_ativa:
                return
            
            self.keyboard_controller.press(char)
            time.sleep(0.001)
            self.keyboard_controller.release(char)
            time.sleep(0.001)
        
        # Pressionar Enter
        self.keyboard_controller.press(Key.enter)
        self.keyboard_controller.release(Key.enter)
    
    def cancelar_contagem(self):
        self.contagem_ativa = False
        self.lbl_contador.config(text="")
        self.lbl_status.config(text="Operação cancelada")
        self.btn_iniciar.config(state=tk.NORMAL)
        self.btn_cancelar.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = EmuladorDigitacaoApp(root)
    root.mainloop()