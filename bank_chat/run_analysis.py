"""Run the bank-chat notebook with IPython and save its tables and embedded figures."""
import base64
import io
import json
import os
from contextlib import redirect_stdout
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from IPython.core.interactiveshell import InteractiveShell


def main():
    os.chdir(Path(__file__).resolve().parent)
    notebook = Path("RM_bank_chat_final.ipynb")
    document = json.loads(notebook.read_text(encoding="utf-8"))
    shell = InteractiveShell.instance()
    shell.display_formatter.formatters["text/html"].enabled = True
    # Preserve the output order when a cell prints text and then displays a table.
    def flush():
        if stream.tell():
            outputs.append({"output_type": "stream", "name": "stdout", "text": stream.getvalue()})
            stream.seek(0)
            stream.truncate()

    def publish(data, metadata=None, **kwargs):
        flush()
        outputs.append({"output_type": "display_data", "data": data, "metadata": metadata or {}})

    def show():
        for number in plt.get_fignums():
            fig = plt.figure(number)
            buffer = io.BytesIO()
            fig.savefig(buffer, format="png", bbox_inches="tight")
            publish({"image/png": base64.b64encode(buffer.getvalue()).decode("ascii"),
                     "text/plain": repr(fig)})
            plt.close(fig)

    shell.display_pub.publish = publish
    plt.show = show
    code_cells = [c for c in document["cells"] if c["cell_type"] == "code"]
    for index, cell in enumerate(code_cells, start=1):
        outputs = []
        stream = io.StringIO()
        with redirect_stdout(stream):
            result = shell.run_cell("".join(cell["source"]), store_history=True)
            flush()
        result.raise_error()
        cell.update(execution_count=index, outputs=outputs)
    temporary = notebook.with_suffix(".tmp")
    temporary.write_text(json.dumps(document, ensure_ascii=False, indent=1), encoding="utf-8")
    temporary.replace(notebook)
    print(f"Completed {len(code_cells)} cells. See results/metrics.json.")


if __name__ == "__main__":
    main()
