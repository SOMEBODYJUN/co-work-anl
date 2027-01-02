#include <QtNetwork/QSslCertificate>
#include <QtNetwork/QSslConfiguration>
#include <QtCore/QString>
#include <cstdio>
__attribute__((constructor)) static void add_environment_ca() {
    const auto certs = QSslCertificate::fromPath(QStringLiteral("/opt/codex/browser-runtime/acs-proxy-ca-bundle.pem"));
    if (certs.isEmpty()) { std::fprintf(stderr, "Environment CA bundle empty; refusing trust setup\n"); return; }
    auto config = QSslConfiguration::defaultConfiguration();
    config.addCaCertificates(certs);
    QSslConfiguration::setDefaultConfiguration(config);
    std::fprintf(stderr, "Added %lld environment CA certificates; TLS verification remains enabled\n", static_cast<long long>(certs.size()));
}
