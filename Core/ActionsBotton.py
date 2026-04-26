from tkinter import filedialog, messagebox
import tkinter as tk

class Actions:
    def __init__(self, main_window):
        self.main_window = main_window
        
        
        
####Logica de los botones
    def abrir_archivo(self):
        ruta= filedialog.askopenfilename(
        title="seleccionar archivo SQL",
        filetypes=[("Archivos de texto", "*.txt"),("Todos los archivos", "*.*")]
        )
        if not ruta:
            return
        
        try:
            with open(ruta, "r", encoding="utf-8") as f:
                contenido = f.read()
                
                self.main_window.entrada.delete("1.0", tk.END)
                self.main_window.entrada.insert("1.0", contenido)
                
                self.ejecutar_analisis()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir el archivo: \n{str(e)}")

    def ejecutar_analisis(self):
        codigo = self.main_window.entrada.get("1.0", tk.END).strip()

        if not codigo:
            messagebox.showwarning("Aviso", "No hay texto para analizar")
            return

        self.main_window.salida.delete("1.0", tk.END)
####
####
        tokens, errores = self.main_window.lexer.analizar(codigo)
        
        self.main_window.salida.insert(tk.END, "Tokens encontrados\n\n")
        for token in tokens:
            self.main_window.salida.insert(tk.END, str(token) + "\n")

