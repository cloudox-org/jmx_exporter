%global debug_package %{nil}

Name: jmx_exporter
Version: 1.6.0
Release: 1%{?dist}
BuildArch: noarch
Summary: Prometheus exporter for mBeans scrape and expose.
License: ASL 2.0
URL:     https://github.com/prometheus/%{name}

Source0: https://github.com/prometheus/jmx_exporter/releases/download/%{version}/jmx_prometheus_javaagent-%{version}.jar
Source1: %{name}.service
Source2: %{name}.default

Requires: java
Requires: systemd

%description
A Collector that can configurable scrape and expose mBeans of a JMX target. It meant to be run as a Java Agent, exposing an HTTP server and scraping the local JVM.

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
%dir %attr(755, prometheus, prometheus)%{_sharedstatedir}/prometheus

%changelog
* Thu Aug 06 2026 Ivan Garcia <igarcia@cloudox.org> - 1.6.0
- Initial packaging for the 1.6.0 branch
* Fri Apr 10 2026 Ivan Garcia <igarcia@cloudox.org> - 1.5.0
- Initial packaging for the 1.5.0 branch
