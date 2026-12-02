import tkinter as tk
from tkinter import filedialog, messagebox
from pypdf import PdfWriter, PdfReader
from pathlib import Path


def juntar_pdfs():
    arquivos = filedialog.askopenfilenames(
        title="Selecione os arquivos PDF",
        filetypes=[("Arquivos PDF", "*.pdf")]
    )

    if not arquivos:
        return

    # Ordena pelo nome do arquivo
    arquivos = sorted(arquivos, key=lambda x: Path(x).name.lower())

    destino = filedialog.asksaveasfilename(
        title="Salvar PDF final",
        defaultextension=".pdf",
        initialfile="PDF_unificado.pdf",
        filetypes=[("Arquivo PDF", "*.pdf")]
    )

    if not destino:
        return

    # Evita sobrescrever um dos PDFs de origem
    if Path(destino).resolve() in {Path(a).resolve() for a in arquivos}:
        messagebox.showerror(
            "Erro",
            "Escolha um destino diferente dos arquivos originais."
        )
        return

    escritor = PdfWriter()

    try:
        total_paginas = 0

        for arquivo in arquivos:
            leitor = PdfReader(arquivo)

            if leitor.is_encrypted:
                raise ValueError(
                    f"O arquivo está protegido por senha:\n{arquivo}"
                )

            escritor.append(leitor)
            total_paginas += len(leitor.pages)

        with open(destino, "wb") as pdf_final:
            escritor.write(pdf_final)

        messagebox.showinfo(
            "Concluído!",
            f"PDFs unidos com sucesso!\n\n"
            f"Arquivos: {len(arquivos)}\n"
            f"Páginas: {total_paginas}\n\n"
            f"Salvo em:\n{destino}"
        )

    except Exception as erro:
        messagebox.showerror("Erro ao juntar PDFs", str(erro))
    finally:
        escritor.close()


janela = tk.Tk()
janela.title("Unificador de PDFs")
janela.geometry("420x220")
janela.resizable(False, False)

tk.Label(
    janela,
    text="UNIFICADOR DE PDFs",
    font=("Arial", 16, "bold")
).pack(pady=25)

tk.Label(
    janela,
    text="Selecione vários PDFs e transforme-os em um único arquivo."
).pack(pady=5)

tk.Button(
    janela,
    text="Selecionar PDFs e Unificar",
    font=("Arial", 11, "bold"),
    command=juntar_pdfs,
    width=28,
    height=2
).pack(pady=20)

janela.mainloop()
