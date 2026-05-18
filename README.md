# Manipulação de Documentos com Python

Este repositório reúne scripts simples e práticos desenvolvidos em Python para automação de tarefas relacionadas à manipulação de arquivos e documentos.

O objetivo do projeto é praticar automação com Python em situações comuns do dia a dia, como organização automática de arquivos em pastas e mesclagem de documentos PDF.
## Tecnologias utilizadas

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-FFCA28?style=for-the-badge&logo=python&logoColor=black)
![PyPDF2](https://img.shields.io/badge/PyPDF2-DC382D?style=for-the-badge&logo=adobeacrobatreader&logoColor=white)
![Pathlib](https://img.shields.io/badge/Pathlib-4B8BBE?style=for-the-badge&logo=python&logoColor=white)
![OS](https://img.shields.io/badge/OS-6E6E6E?style=for-the-badge&logo=windows&logoColor=white)
![Automação](https://img.shields.io/badge/Automa%C3%A7%C3%A3o-00A86B?style=for-the-badge&logo=gear&logoColor=white)
![PDF](https://img.shields.io/badge/PDF-EA4335?style=for-the-badge&logo=adobeacrobatreader&logoColor=white)

## Projetos incluídos

### 1. Organizador de Arquivos por Extensão

Script responsável por organizar automaticamente os arquivos de uma pasta selecionada pelo usuário, separando-os em subpastas conforme sua extensão.

O programa abre uma janela para seleção de diretório e, em seguida, move os arquivos encontrados para categorias como:

- imagens;
- planilhas;
- PDFs;
- vídeos;
- documentos;
- slides;
- outros.

#### Categorias utilizadas

```python
locais = {
    "imagens": [".png", ".jpg"],
    "planilhas": [".xlsx"],
    "PDFs": [".pdf"],
    "videos": [".mp4"],
    "docs": [".docx"],
    "slides": [".odp", ".pptx"],
    "outros": []
}
```
## 2. Mesclador de PDFs

Script responsável por unir dois ou mais arquivos PDF em um único documento final.

O programa abre uma janela para o usuário selecionar os arquivos PDF desejados e, depois, outra janela para escolher onde salvar o arquivo final.

---

## Funcionamento

1. O usuário seleciona os PDFs que deseja mesclar.
2. O script valida se pelo menos dois arquivos foram selecionados.
3. Os PDFs são ordenados pelo nome.
4. O usuário escolhe o local e o nome do arquivo final.
5. O programa impede que o PDF final seja salvo por cima de um dos arquivos selecionados.
6. O arquivo final é gerado em formato `.pdf`.

---

## Recursos implementados

- Seleção de múltiplos PDFs;
- Escolha personalizada do local de saída;
- Validação de arquivos vazios;
- Validação para impedir sobrescrita incorreta;
- Mensagens de aviso, erro e sucesso;
- Ordenação dos PDFs pelo nome.

---

## Exemplo de uso

Arquivos selecionados:

```text
01-introducao.pdf
02-desenvolvimento.pdf
03-conclusao.pdf

## Bibliotecas necessárias

Para executar o projeto de mesclagem de PDFs, instale a biblioteca `PyPDF2`:

pip install PyPDF2


Ou, no Windows:


python -m pip install PyPDF2
```

O `tkinter`, `os` e `pathlib` já fazem parte da biblioteca padrão do Python.

---

## Estrutura sugerida do repositório

```text
manipulacao-de-documentos/
│
├── organizador-arquivos/
│   └── main.py
│
├── mesclador-pdf/
│   └── mergePDF.py
│
└── README.md
```

---

## Como executar

### Organizador de arquivos

Acesse a pasta do script:

```bash
cd organizador-arquivos
```

Execute:

```bash
python main.py
```

Em seguida, selecione a pasta que deseja organizar.

---

### Mesclador de PDFs

Acesse a pasta do script:

```bash
cd mesclador-pdf
```

Execute:

```bash
python mergePDF.py
```

Depois:

1. Selecione os PDFs desejados;
2. Escolha onde salvar o PDF final;
3. Aguarde a mensagem de sucesso.

---

## Observações importantes

No mesclador de PDFs, recomenda-se nomear os arquivos com numeração para garantir a ordem correta da mesclagem:

```text
01-primeiro.pdf
02-segundo.pdf
03-terceiro.pdf
```

No organizador de arquivos, caso já exista um arquivo com o mesmo nome na pasta de destino, o arquivo antigo será substituído.

---

## Objetivo do projeto

Este repositório foi criado com fins de estudo e prática em automação com Python, com foco em tarefas simples, úteis e aplicáveis em contextos reais de organização de documentos.

Os scripts demonstram conceitos como:

* Manipulação de arquivos e diretórios;
* Uso de janelas para seleção de arquivos e pastas;
* Automação de tarefas repetitivas;
* Tratamento básico de caminhos;
* Organização de documentos;
* Geração de arquivos PDF combinados.

---

## Possíveis melhorias futuras

* Adicionar interface gráfica completa;
* Permitir escolha personalizada das categorias de arquivos;
* Gerar logs das ações realizadas;
* Evitar substituição automática de arquivos duplicados;
* Permitir reordenar PDFs manualmente antes da mesclagem;
* Empacotar os scripts em um executável `.exe`;
* Adicionar testes automatizados.
