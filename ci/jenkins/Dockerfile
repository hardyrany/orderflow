FROM jenkins/jenkins:lts-jdk21

USER root

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    ca-certificates \
    curl \
    gnupg && \
    install -m 0755 -d /etc/apt/keyrings && \
    curl -fsSL https://download.docker.com/linux/debian/gpg -o /etc/apt/keyrings/docker.asc && \
    chmod a+r /etc/apt/keyrings/docker.asc && \
    echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/debian bookworm stable" > /etc/apt/sources.list.d/docker.list && \
    apt-get update && \
    apt-get install -y --no-install-recommends docker-ce-cli && \
    rm -rf /var/lib/apt/lists/*

ARG DOCKER_GID=1001
RUN groupadd -f -g ${DOCKER_GID} docker && usermod -aG docker jenkins

RUN mkdir -p /workspace && chown -R jenkins:jenkins /workspace

ENV TMPDIR=/var/jenkins_home/tmp
RUN mkdir -p /var/jenkins_home/tmp && chown -R jenkins:jenkins /var/jenkins_home/tmp

USER jenkins