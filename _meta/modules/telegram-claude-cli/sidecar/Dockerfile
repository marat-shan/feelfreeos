FROM node:22-bookworm-slim

ARG CLAUDE_CODE_VERSION=latest
RUN apt-get update \
    && apt-get install -y --no-install-recommends python3 python3-pip tini \
    && rm -rf /var/lib/apt/lists/* \
    && npm install -g "@anthropic-ai/claude-code@${CLAUDE_CODE_VERSION}"

WORKDIR /app
COPY requirements.txt /app/requirements.txt
RUN python3 -m pip install --break-system-packages --no-cache-dir -r /app/requirements.txt

COPY server.py entrypoint.py /app/
COPY settings.json /config/settings.json
RUN mkdir -p /state /shared /files/telegram-cli /home/claude/.claude/skills \
    && chown -R 1000:1000 /app /config /state /shared /files /home/claude

USER 1000:1000
ENTRYPOINT ["/usr/bin/tini", "--", "python3", "/app/entrypoint.py"]
