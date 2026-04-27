# RU: Опциональная интеграция с PPIx::Regexp — по умолчанию выключена (включение: rpmbuild ... --with ppix_regexp).
# EN: Optional integration with PPIx::Regexp is disabled by default (enable with: rpmbuild ... --with ppix_regexp).
%bcond_with ppix_regexp

Name:           perl-PPIx-QuoteLike
Version:        0.023
Release:        1%{?dist}
BuildArch:      noarch

Summary:        Parse Perl string literals and string-literal-like things
Summary(ru):    Разбор строковых литералов Perl

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/PPIx-QuoteLike
Source0:        https://cpan.metacpan.org/authors/id/W/WY/WYANT/PPIx-QuoteLike-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  coreutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76

BuildRequires:  perl(Carp)
BuildRequires:  perl(Config)
BuildRequires:  perl(constant)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(lib)
BuildRequires:  perl(strict)
BuildRequires:  perl(warnings)

BuildRequires:  perl(base)
BuildRequires:  perl(Encode)
BuildRequires:  perl(List::Util)
BuildRequires:  perl(PPI::Document) >= 1.238
BuildRequires:  perl(PPI::Dumper) >= 1.238
BuildRequires:  perl(re)
BuildRequires:  perl(Readonly)
BuildRequires:  perl(Scalar::Util)

BuildRequires:  perl(charnames)
BuildRequires:  perl(open)
BuildRequires:  perl(Test::More) >= 0.88

%if %{with ppix_regexp}
BuildRequires:  perl(PPIx::Regexp)
Recommends:     perl(PPIx::Regexp)
%endif

Requires:       perl(PPI::Document) >= 1.238
Requires:       perl(PPI::Dumper) >= 1.238

# RU: Генераторы иногда добавляют зависимости без версии на PPI::*; оставляем только версионированные Requires выше.
# EN: Generators may add unversioned PPI::* requirements; keep only the versioned Requires above.
%global __requires_exclude %{?__requires_exclude:%__requires_exclude|}^perl\\((PPI::Document|PPI::Dumper)\\)$

%description
This Perl class parses Perl string literals and things that are reasonably like
string literals. Its real reason for being is to find interpolated variables
for Perl::Critic policies and similar code.

%description -l ru
PPIx::QuoteLike — класс для разбора строковых литералов Perl и конструкций,
которые на них похожи. Практическая причина существования — обнаружение
интерполированных переменных для политик Perl::Critic и похожего кода.

%package tests
Summary:        Tests for %{name}
Summary(ru):    Тесты для %{name}
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       perl(open)
Requires:       perl(PPI::Document) >= 1.238
Requires:       perl-Test-Harness

%description -n %{name}-tests
Test suite shipped with %{name}. Run it with "%{_libexecdir}/%{name}/test".
This is split out to keep the main package lightweight.

%description -l ru -n %{name}-tests
Набор тестов из исходников %{name}. Запуск: "%{_libexecdir}/%{name}/test".
Тесты вынесены в отдельный подпакет, чтобы базовая установка оставалась лёгкой.

%prep
%autosetup -n PPIx-QuoteLike-%{version}

# RU: Примеры из eg/ — демонстрационные файлы, а не утилиты: снимаем exec-bit (shebang не трогаем).
# EN: Files in eg/ are examples, not utilities: clear exec-bit (do not rewrite shebangs).
chmod -x eg/pqldump eg/variables 2>/dev/null || :

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

# RU: Установка тестов в подпакет tests.
# EN: Install tests into the tests subpackage.
mkdir -p %{buildroot}%{_libexecdir}/%{name}
cp -a t %{buildroot}%{_libexecdir}/%{name}

cat > %{buildroot}%{_libexecdir}/%{name}/test << 'EOF'
#!/bin/sh
set -e
cd "$(dirname "$0")"
NPROC="$(getconf _NPROCESSORS_ONLN 2>/dev/null || echo 1)"
exec prove -I . -j "${NPROC}"
EOF
chmod +x %{buildroot}%{_libexecdir}/%{name}/test

%check
NPROC="$(getconf _NPROCESSORS_ONLN 2>/dev/null || echo 1)"
export HARNESS_OPTIONS="j${NPROC}"
%make_build test

%files -f %{name}.files
%license LICENSES/*
%doc Changes CONTRIBUTING README eg

%files tests
%{_libexecdir}/%{name}

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 0.023-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
