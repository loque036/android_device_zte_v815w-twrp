# Build environment for MTK phones' old TWRP trees (kis2max: twrp-5.1 / Android 5.1, 2026-12-09)
FROM ubuntu:14.04

ENV DEBIAN_FRONTEND=noninteractive
RUN dpkg --add-architecture i386 && apt-get update && apt-get install -y --no-install-recommends \
      bc bison build-essential ca-certificates ccache curl flex g++-multilib gcc-multilib git-core \
      gnupg gperf lib32ncurses5-dev lib32readline-gplv2-dev lib32z1-dev libc6-dev-i386 libncurses5-dev \
      libxml2-utils lzop openjdk-7-jdk python python3 rsync schedtool squashfs-tools xsltproc zip unzip \
      zlib1g-dev sudo less nano procps file cpio xz-utils pigz \
    && rm -rf /var/lib/apt/lists/*

RUN groupadd -g 1000 yumeki && useradd -m -u 1000 -g 1000 -s /bin/bash yumeki \
    && echo 'yumeki ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/yumeki

ENV USE_CCACHE=1 CCACHE_DIR=/ccache LC_ALL=C
USER yumeki
WORKDIR /src
