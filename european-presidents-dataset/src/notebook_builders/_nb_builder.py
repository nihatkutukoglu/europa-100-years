"""Helper to assemble .ipynb files from (cell_type, source) tuples."""
import nbformat as nbf


def build_notebook(cells, path):
    nb = nbf.v4.new_notebook()
    nb["cells"] = []
    for ctype, src in cells:
        if ctype == "md":
            nb["cells"].append(nbf.v4.new_markdown_cell(src))
        else:
            nb["cells"].append(nbf.v4.new_code_cell(src))
    nb["metadata"] = {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3"},
    }
    with open(path, "w") as f:
        nbf.write(nb, f)
    print("wrote", path)
