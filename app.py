import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import threading
from processar_xml import processar_xmls
import os

class LeitorXMLApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Leitor de XML Avançado")
        self.root.geometry("620x380")
        self.root.resizable(False, False)

        # Ícone do app
        if os.path.exists("logo.ico"):
            self.root.iconbitmap("logo.ico")

        self.pasta_xml = tk.StringVar()
        self.pasta_saida = tk.StringVar()

        self.criar_interface()

    def criar_interface(self):
        self.root.configure(bg="#f4f6f8")

        titulo = tk.Label(
            self.root,
            text="Leitor de XML Avançado",
            font=("Segoe UI", 18, "bold"),
            bg="#f4f6f8"
        )
        titulo.pack(pady=15)

        self._campo_pasta("📂 Pasta dos XMLs", self.pasta_xml, self.selecionar_pasta_xml)
        self._campo_pasta("💾 Salvar em", self.pasta_saida, self.selecionar_pasta_saida)

        self.progress = ttk.Progressbar(
            self.root,
            orient="horizontal",
            length=460,
            mode="determinate"
        )
        self.progress.pack(pady=20)

        frame_botoes = tk.Frame(self.root, bg="#f4f6f8")
        frame_botoes.pack(pady=10)

        self.btn_processar = tk.Button(
            frame_botoes,
            text="▶ Processar XMLs",
            bg="#0aa2c0",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            width=20,
            relief="flat",
            command=self.processar
        )
        self.btn_processar.grid(row=0, column=0, padx=10)

        btn_fechar = tk.Button(
            frame_botoes,
            text="✖ Fechar",
            bg="#d9534f",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            width=12,
            relief="flat",
            command=self.root.destroy
        )
        btn_fechar.grid(row=0, column=1, padx=10)

    def _campo_pasta(self, texto, variavel, comando):
        frame = tk.Frame(self.root, bg="#f4f6f8")
        frame.pack(pady=6)

        tk.Label(
            frame,
            text=texto,
            font=("Segoe UI", 10),
            bg="#f4f6f8",
            width=18,
            anchor="w"
        ).grid(row=0, column=0)

        tk.Entry(
            frame,
            textvariable=variavel,
            width=42
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            frame,
            text="Selecionar",
            command=comando
        ).grid(row=0, column=2)

    def selecionar_pasta_xml(self):
        pasta = filedialog.askdirectory()
        if pasta:
            self.pasta_xml.set(pasta)

    def selecionar_pasta_saida(self):
        pasta = filedialog.askdirectory()
        if pasta:
            self.pasta_saida.set(pasta)

    def processar(self):
        if not self.pasta_xml.get() or not self.pasta_saida.get():
            messagebox.showwarning("Atenção", "Selecione as pastas necessárias.")
            return

        self.btn_processar.config(state="disabled")
        self.progress["value"] = 0

        threading.Thread(target=self.executar).start()

    def atualizar_progresso(self, atual, total):
        self.progress["value"] = int((atual / total) * 100)

    def executar(self):
        try:
            processar_xmls(
                self.pasta_xml.get(),
                self.pasta_saida.get(),
                callback_progresso=self.atualizar_progresso
            )
            messagebox.showinfo("Sucesso", "Processamento finalizado com sucesso!")
        except Exception as e:
            messagebox.showerror("Erro", str(e))
        finally:
            self.btn_processar.config(state="normal")

if __name__ == "__main__":
    root = tk.Tk()
    app = LeitorXMLApp(root)
    root.mainloop()
