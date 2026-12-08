# medextractor

Extract structured fields from clinical text using
[`lion-ai/medextractor-liquid`](https://huggingface.co/lion-ai/medextractor-liquid)
and Transformers.

## Develop in a container

The devcontainer uses Linux, Python 3.12, uv, and CPU-only PyTorch. This lets
an Intel Mac use Linux PyTorch wheels without installing PyTorch on macOS.
The setup uses uv's [PyTorch CPU index configuration](https://docs.astral.sh/uv/guides/integration/pytorch/).

1. Start a Docker-compatible runtime (for example, Rancher Desktop with the
   `dockerd` engine, or Docker Desktop).
2. Open this folder in VS Code with the **Dev Containers** extension installed
   (`ms-vscode-remote.remote-containers`).
3. Run **Dev Containers: Reopen in Container** from the command palette.
   The first build downloads the image and runs `uv sync --locked` automatically.
4. In the container terminal, check the environment:

   ```sh
   uv run python -c "import torch, transformers; print('PyTorch:', torch.__version__); print('Transformers:', transformers.__version__); print('CUDA:', torch.cuda.is_available())"
   ```

5. Run the extraction example:

   ```sh
   uv run python -m medextractor.main
   ```

The `medextractor` console command currently prints a greeting; use the module
command above for extraction. The first extraction run downloads the model from
Hugging Face and executes its custom Python code (`trust_remote_code=True`).

The container environment lives at `/home/vscode/.venvs/medextractor`, separate
from the host's `.venv`. uv and Hugging Face downloads are stored in a Docker
volume so rebuilding the container reuses them. Removing that volume removes
the cached downloads. Source edits are saved in your local repository.

After changing dependencies, run `uv sync` inside the container and keep both
`pyproject.toml` and `uv.lock` together. After changing `.devcontainer`, run
**Dev Containers: Rebuild Container**.

Pylance is enabled for autocomplete and type checking. VS Code skips watching
the host's `.venv` through `.vscode/settings.json`. Use **Developer: Reload Window**
after changing workspace settings; a container rebuild is not required.

This setup runs on CPU and still uses your Mac's RAM, disk, and processor.
It addresses package compatibility; it does not add GPU acceleration or more
memory. If local resources are insufficient, the same devcontainer can be used
on a remote Linux host or in GitHub Codespaces.
