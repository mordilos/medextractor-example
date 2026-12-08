FROM mcr.microsoft.com/devcontainers/python:3.12-bookworm

COPY --from=ghcr.io/astral-sh/uv:0.12.23 /uv /uvx /usr/local/bin/

# Keep Linux packages separate from the Mac's existing .venv.
ENV UV_PROJECT_ENVIRONMENT=/home/vscode/.venvs/medextractor \
    UV_LINK_MODE=copy \
    UV_PYTHON=/usr/local/bin/python \
    UV_PYTHON_DOWNLOADS=never \
    HF_HOME=/home/vscode/.cache/huggingface
ENV PATH="/home/vscode/.venvs/medextractor/bin:${PATH}"

RUN mkdir -p /home/vscode/.cache/huggingface /home/vscode/.venvs \
    && chown -R vscode:vscode /home/vscode/.cache /home/vscode/.venvs
