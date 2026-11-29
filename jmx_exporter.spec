%global debug_package %{nil}

Name: jmx_exporter
Version: 1.7.0
Release: 1%{?dist}
BuildArch: noarch
Summary: Prometheus exporter for JMX MBean metrics
License: ASL 2.0
URL:     https://github.com/prometheus/%{name}

Source0: https://github.com/prometheus/jmx_exporter/releases/download/%{version}/jmx_prometheus_javaagent-%{version}.jar
Source1: %{name}.service
Source2: %{name}.default

Requires: java
Requires: systemd

%description
A collector that can configurably scrape and expose MBeans of a JMX target. It is
meant to be run as a Java agent, exposing an HTTP server and scraping the local JVM.

%prep

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 644 %{SOURCE0} %{buildroot}%{_datarootdir}/prometheus/%{name}/%{name}.jar
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin -c "Prometheus services" prometheus
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_datarootdir}/prometheus/%{name}/%{name}.jar
%{_unitdir}/%{name}.service
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, prometheus, prometheus) %{_sharedstatedir}/prometheus

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 1.7.0-1
- Update to 1.7.0
- Publish RPMs as GitHub release assets instead of copying them over SSH
- [FEATURE] SSL PEM support: the HTTP server can use PEM-encoded certificate and
  private key files (httpServer.ssl.pem.*) instead of a Java keystore
- [FEATURE] Configurable Java agent logging backend (native or jul), selected with
  -Djmx.prometheus.exporter.logging.backend or JMX_PROMETHEUS_EXPORTER_LOGGING_BACKEND
- [FEATURE] Performance optimizations for collector scraping, rule matching/caching,
  configuration loading and credential caching
- [BUGFIX] JVM no longer hangs on exit when httpServer.ssl is configured
- [BUGFIX] Fix credential caching; invalid credentials are never cached
- [BUGFIX] Fix configuration precedence
- [BUGFIX] Fix security edge cases in the HTTP server
- [BUGFIX] Fix NullPointerException when an MBean reports an attribute missing from MBeanInfo
- [BUGFIX] Fix jar shading for the Java agent and isolator Java agent
- [BUGFIX] Isolator class loader no longer fails on JDK 8 when a package is already defined
- [BUGFIX] Revert Caffeine to a version that keeps Java 8 compatibility
- [CHANGE] Remove the Bouncy Castle library dependency
- [CHANGE] Multiple dependency updates
* Thu Aug 06 2026 Ivan Garcia <igarcia@cloudox.org> - 1.6.0-1
- Initial packaging for the 1.6.0 branch
* Fri Apr 10 2026 Ivan Garcia <igarcia@cloudox.org> - 1.5.0-1
- Initial packaging for the 1.5.0 branch
