import tkinter as tk
from tkinter import filedialog, messagebox
from Core.Logica import AnalizadorLexico
from Core.ActionsBotton import Actions
##from UI.styles from configurar_estilos
class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Mini Analizador SQL (POO)")
        self.root.geometry("600x450")
        self.root.configure(bg="#f0f0f0")

        self.analizador = AnalizadorLexico()
        self.lexer = self.analizador
        self.actions = Actions(self)
        self.actions.analizador = self.analizador

        
        self.crear_interfaz()

    def crear_interfaz(self):
        frame = tk.Frame(self.root, bg="#f0f0f0")
        frame.pack(padx=15, pady=15, fill="both", expand=True)

        tk.Label(frame, text="Entrada SQL", font=("Arial", 12, "bold"), bg="#f0f0f0").pack(anchor="w")
        
        self.entrada = tk.Text(frame, height=6, bd=3, relief="solid", font=("Consolas", 11))
        self.entrada.pack(fill="x", pady=5)
        
        
        
#####Estilos de botones separar
        frame_botones = tk.Frame(frame, bg="#f0f0f0")
        frame_botones.pack(pady=5)

        tk.Button(
            frame_botones,
            text="Abrir archivo .txt",
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.actions.abrir_archivo
        ).pack(side="left", padx=5)

        tk.Button(
            frame_botones,
            text="Analizar",
            bg="#2196F3",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.actions.ejecutar_analisis
        ).pack(side="left", padx=5)


        tk.Label(frame, text="Resultado", font=("Arial", 12, "bold"), bg="#f0f0f0").pack(anchor="w", pady=(10, 0))

        self.salida = tk.Text(frame, height=10, bd=3, relief="solid", font=("Consolas", 11))
        self.salida.pack(fill="both", expand=True, pady=5)
        
