from PyPDF2 import PdfMerger
from pathlib import Path
from tkinter import Tk
from tkinter.filedialog import askopenfilenames, asksaveasfilename
from tkinter.messagebox import showinfo, showerror, showwarning


def mesclar_pdfs():
    root = Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    arquivos_pdf = askopenfilenames(
        parent=root,
        title="Selecione os PDFs que deseja mesclar",
        filetypes=[("Arquivos PDF", "*.pdf")]
    )

    if not arquivos_pdf:
        showwarning("Aviso", "Nenhum PDF foi selecionado.")
        root.destroy()
        return

    arquivos_pdf = [Path(arquivo) for arquivo in arquivos_pdf]
    arquivos_pdf = sorted(arquivos_pdf, key=lambda arquivo: arquivo.name.lower())

    print("\nPDFs selecionados:")
    for arquivo in arquivos_pdf:
        print(f"- {arquivo}")

    if len(arquivos_pdf) < 2:
        showwarning("Aviso", "Selecione pelo menos 2 PDFs para mesclar.")
        root.destroy()
        return

    arquivo_saida = asksaveasfilename(
        parent=root,
        title="Salvar PDF final como",
        defaultextension=".pdf",
        filetypes=[("Arquivo PDF", "*.pdf")],
        initialfile="PDF_Final.pdf"
    )

    if not arquivo_saida:
        showwarning("Aviso", "Nenhum local de saída foi escolhido.")
        root.destroy()
        return

    arquivo_saida = Path(arquivo_saida)

    if arquivo_saida.resolve() in [arquivo.resolve() for arquivo in arquivos_pdf]:
        showerror(
            "Erro",
            "O PDF final não pode ser salvo por cima de um dos PDFs selecionados."
        )
        root.destroy()
        return

    merger = PdfMerger()
    arquivos_adicionados = 0

    try:
        for arquivo in arquivos_pdf:
            if not arquivo.exists():
                raise FileNotFoundError(f"Arquivo não encontrado: {arquivo}")

            if arquivo.stat().st_size == 0:
                raise ValueError(f"O arquivo está vazio: {arquivo.name}")

            print(f"Adicionando ao PDF final: {arquivo.name}")
            merger.append(str(arquivo))
            arquivos_adicionados += 1

        if arquivos_adicionados == 0:
            raise ValueError("Nenhum PDF foi adicionado ao arquivo final.")

        with open(arquivo_saida, "wb") as saida:
            merger.write(saida)

        print(f"\nTotal de PDFs adicionados: {arquivos_adicionados}")
        print(f"PDF gerado com sucesso: {arquivo_saida}")

        showinfo(
            "Sucesso",
            f"PDF gerado com sucesso!\n\nTotal de PDFs adicionados: {arquivos_adicionados}"
        )

    except Exception as erro:
        print(f"Erro ao mesclar PDFs: {erro}")
        showerror("Erro ao mesclar PDFs", str(erro))

        if arquivo_saida.exists():
            arquivo_saida.unlink()

    finally:
        merger.close()
        root.destroy()


if __name__ == "__main__":
    mesclar_pdfs()