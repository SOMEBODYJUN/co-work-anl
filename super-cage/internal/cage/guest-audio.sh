# Virtual output plus a fixed, session-owned microphone source. The microphone
# pipe only accepts PCM from the authenticated workbench audio-input stream;
# Pulse module loading remains disabled.
if ! command -v pulseaudio >/dev/null || ! command -v parec >/dev/null; then
  sudo env DEBIAN_FRONTEND=noninteractive APT_CONFIG="${CAGE_APT_CONFIG:-/dev/null}" apt-get -o DPkg::Lock::Timeout=60 update </dev/null
  sudo env DEBIAN_FRONTEND=noninteractive APT_CONFIG="${CAGE_APT_CONFIG:-/dev/null}" apt-get -o DPkg::Lock::Timeout=60 install -y --no-install-recommends pulseaudio pulseaudio-utils </dev/null
fi
if ! id cage >/dev/null 2>&1; then
  sudo useradd --create-home --home-dir /home/cage --shell /bin/bash cage
fi
if ! id cage-browser >/dev/null 2>&1; then
  sudo useradd --create-home --home-dir /home/cage-browser --shell /bin/bash cage-browser
fi
getent group cage-audio >/dev/null || sudo groupadd --system cage-audio
sudo usermod -a -G cage-audio cage
sudo usermod -a -G cage-audio cage-browser
sudo install -d -m 0755 /etc/claude-cage /etc/pulse/client.conf.d
sudo tee /etc/pulse/client.conf.d/99-cage.conf >/dev/null <<'CLIENT'
default-server = unix:/run/cage-audio/native
autospawn = no
CLIENT
sudo tee /etc/claude-cage/audio.pa >/dev/null <<'PULSE'
load-module module-null-sink sink_name=cage_output rate=48000 channels=2 format=s16le sink_properties=device.description=Cage
load-module module-native-protocol-unix socket=/run/cage-audio/native auth-anonymous=0 auth-cookie-enabled=0 auth-group-enable=1 auth-group=cage-audio
load-module module-pipe-source source_name=cage_microphone file=/var/lib/cage-audio/microphone.pcm format=s16le rate=48000 channels=1 source_properties=device.description=Cage_Microphone
set-default-sink cage_output
set-default-source cage_microphone
PULSE
# The independent Firefox service must not join cage-audio: that group also
# owns the shared clipboard staging area. Give it an audio-only endpoint.
if id cage-firefox >/dev/null 2>&1 && getent group cage-firefox >/dev/null; then
  sudo install -d -m 0710 -o cage -g cage-firefox /var/lib/cage-firefox-audio
  printf '%s\n' 'load-module module-native-protocol-unix socket=/var/lib/cage-firefox-audio/native auth-anonymous=0 auth-cookie-enabled=0 auth-group-enable=1 auth-group=cage-firefox' | sudo tee -a /etc/claude-cage/audio.pa >/dev/null
fi
if cage_is_ubuntu; then
  # snapd gives Chromium a private mount namespace. Publish the same sink
  # through a group-authenticated socket inside chromium's common data.
  sudo install -d -m 0750 -o cage -g cage-audio /var/snap/chromium/common/audio
  printf '%s\n' 'load-module module-native-protocol-unix socket=/var/snap/chromium/common/audio/native auth-anonymous=0 auth-cookie-enabled=0 auth-group-enable=1 auth-group=cage-audio' | sudo tee -a /etc/claude-cage/audio.pa >/dev/null
fi
sudo tee /etc/systemd/system/cage-audio.service >/dev/null <<'UNIT'
[Unit]
Description=Cage virtual audio output
[Service]
User=cage
Group=cage-audio
Environment=HOME=/home/cage
Environment=PULSE_RUNTIME_PATH=/run/cage-audio/runtime
Environment=PULSE_STATE_PATH=/run/cage-audio/state
RuntimeDirectory=cage-audio
RuntimeDirectoryMode=0750
# Pulse creates its FIFO and refuses to load the source if it already exists.
ExecStartPre=/usr/bin/rm -f /var/lib/cage-audio/microphone.pcm
ExecStart=/usr/local/bin/cage-log-run /usr/bin/pulseaudio -n --daemonize=no --exit-idle-time=-1 --disallow-exit --disallow-module-loading --disable-shm=true --realtime=no --high-priority=no --use-pid-file=no --file=/etc/claude-cage/audio.pa
LogNamespace=cage
Restart=on-failure
RestartSec=1
TimeoutStopSec=5
NoNewPrivileges=true
UNIT
sudo install -d -m 0750 -o cage -g cage-audio /run/cage-audio
sudo install -d -m 0700 -o cage -g cage-audio /var/lib/cage-audio
sudo chmod 0644 /etc/claude-cage/audio.pa /etc/pulse/client.conf.d/99-cage.conf /etc/systemd/system/cage-audio.service
sudo systemctl daemon-reload
sudo systemctl reset-failed cage-audio 2>/dev/null || true
sudo systemctl restart cage-audio
cage_audio_ready() {
  test -p /var/lib/cage-audio/microphone.pcm &&
    test "$(pactl --server=unix:/run/cage-audio/native get-default-source)" = cage_microphone
}
for i in $(seq 1 50); do
  if cage_audio_ready 2>/dev/null; then break; fi
  sleep .1
done
cage_audio_ready || { echo '客机音频服务未能创建麦克风，请查看操作详情。' >&2; exit 1; }
if id cage-firefox >/dev/null 2>&1 && getent group cage-firefox >/dev/null; then
  test "$(sudo -u cage-firefox pactl --server=unix:/var/lib/cage-firefox-audio/native get-default-source)" = cage_microphone ||
    { echo '独立 Firefox 无法访问客机麦克风，请查看操作详情。' >&2; exit 1; }
fi
