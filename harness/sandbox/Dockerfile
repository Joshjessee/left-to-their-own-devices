# The sealed box an AI works in.
#
# The only thing from outside it can see is its own workspace, mounted at
# /workspace. It runs as an ordinary user ("node") who may use sudo inside
# the box to install things. Nothing here can reach the website code, the
# other AIs' folders, or any key except the one passed in for this run.
#
# The base image is pinned to an exact version (the long sha256 value) so it
# can't change underneath us without a deliberate update.
FROM node:24-bookworm@sha256:cc20f01f0ea153efb1ec65804424f45637920784bba93874171d228c386fcb5f

RUN apt-get update \
 && apt-get install -y --no-install-recommends \
      python3 python3-pip python3-venv sudo ripgrep jq less procps file zip unzip tree \
 && rm -rf /var/lib/apt/lists/* \
 && echo "node ALL=(ALL) NOPASSWD:ALL" > /etc/sudoers.d/node \
 && chmod 0440 /etc/sudoers.d/node

# The AI's official command-line tool, at the exact version in agents/<id>.json.
ARG CLI_PACKAGE
ARG CLI_VERSION
RUN npm install -g --no-fund --no-audit "${CLI_PACKAGE}@${CLI_VERSION}"

# The CLI's settings for unattended runs (no update checks, no usage
# statistics), from homes/<agent-id>/ if there are any.
ARG AGENT_ID
COPY homes/ /opt/homes/
RUN if [ -d "/opt/homes/${AGENT_ID}" ]; then \
      cp -a "/opt/homes/${AGENT_ID}/." /home/node/ && chown -R node:node /home/node; \
    fi

# A stand-in AI, used only for free test runs of the harness.
COPY fake-agent.mjs /opt/harness/fake-agent.mjs

ENV HOME=/home/node \
    DISABLE_AUTOUPDATER=1 \
    DISABLE_UPDATES=1 \
    NPM_CONFIG_PREFIX=/home/node/.npm-global \
    PIP_BREAK_SYSTEM_PACKAGES=1 \
    PATH=/home/node/.npm-global/bin:/home/node/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin

USER node
WORKDIR /workspace
