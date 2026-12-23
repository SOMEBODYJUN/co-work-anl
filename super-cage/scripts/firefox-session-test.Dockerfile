FROM debian:13

RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    ca-certificates firefox-esr tigervnc-standalone-server tigervnc-tools \
    openbox wmctrl xauth x11-utils x11-xserver-utils python3-xlib python3-gi gir1.2-gtk-3.0 xdg-utils socat dbus-x11 libglib2.0-bin systemd \
    openssl libnss3-tools python3 python3-aiohttp libegl1 libegl-mesa0 libglx-mesa0 libgl1-mesa-dri \
    fonts-dejavu-core fonts-liberation xfonts-base \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --system --user-group --home-dir /var/lib/cage-firefox --shell /usr/sbin/nologin cage-firefox

COPY internal/cage /test/internal/cage
COPY internal/workbench/linux-chatgpt-window*.py /test/internal/workbench/
COPY ui/vendor/novnc /test/novnc
RUN python3 /test/internal/cage/novnc-patch.py /test/novnc
COPY scripts/test-firefox-session.py /test/scripts/test-firefox-session.py

CMD ["sh", "-ec", "python3 /test/internal/workbench/linux-chatgpt-window.test.py && exec python3 /test/scripts/test-firefox-session.py"]
