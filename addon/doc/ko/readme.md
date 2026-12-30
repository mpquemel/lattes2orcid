# Lattes2Orcid — 사용자 매뉴얼

**버전 1.0.0** · 작성자: **Melhym Quemel** — <mpquemel@gmail.com> · [프로젝트 페이지](https://github.com/mpquemel/lattes2orcid)

## 1. 설명

**Lattes2Orcid**(`lattes2orcid`)는 **Lattes Curriculum**(CNPq, 브라질)의 XML 파일을 연구자의 데이터를 **ORCID**로 가져오는 데 도움이 되는 세 가지 파일로 변환합니다:

1. **출판물 BibTeX(`.bib`)** — ORCID **Works**로 가져오기 위한 파일입니다(Works → Add → Add BibTeX). 이 파일에는 서지적 연구 성과만 포함됩니다.
2. **ORCID 3.0 XML**(학력 및 경력) — ORCID API와 함께 사용하거나 구조화된 참고 자료로 활용할 수 있습니다.
3. **접근 가능한 HTML 가이드** — ORCID에 수동으로 입력할 수 있도록 Education 및 Employment 데이터를 정리한 파일로, NVDA에서 **H**, **K** 및 화살표 키로 읽을 수 있는 제목 구조로 구성되어 있습니다.

주요 목적은 **출판물**과 **소속 정보**를 분리하여, Lattes 항목이 ORCID에서 "기타 저작물(other works)"로 표시되는 흔한 문제를 방지하는 것입니다.

## 2. 요구 사항

- **NVDA 2026.1 이상**(Python 3.13, 64-bit).
- **Windows 10 이상**.
- **Lattes Curriculum의 XML 내보내기 파일**(CNPq Lattes 플랫폼에서 다운로드).
- XML 파일이 있는 폴더에 대한 쓰기 권한(세 파일이 같은 폴더에 생성됩니다).
- **인터넷 연결이 필요하지 않습니다.**

## 3. 설치

1. `lattes2orcid-1.0.0.nvda-addon` 패키지를 다운로드합니다.
2. 파일을 직접 열거나 **NVDA 메뉴 → 도구 → 추가 기능 스토어 → 외부 소스에서 설치**로 이동하여 다운로드한 파일을 선택합니다.
3. 설치 확인 창에서 승인하고, 요청 시 NVDA를 다시 시작합니다.
4. **NVDA+Shift+Alt+L**을 눌러 시작합니다.

나중에 제거하려면: **NVDA 메뉴 → 도구 → 추가 기능 스토어 → 설치된 추가 기능 → Lattes2Orcid → 제거**로 이동합니다.

## 4. 명령 및 키보드 단축키

| 단축키 | 범주 | 동작 |
|---|---|---|
| **NVDA+Shift+Alt+L** | Lattes2Orcid | Lattes XML을 선택하는 파일 선택 창을 엽니다. |

> **참고.** 이전 버전에서는 단축키가 **NVDA+L**이었으나, 이는 NVDA *Laptop* 키보드 레이아웃에서 현재 줄을 읽는 기본 명령입니다. 이 충돌을 피하기 위해 단축키가 **NVDA+Shift+Alt+L**로 변경되었습니다. **NVDA 메뉴 → 환경 설정 → 입력 제스처 → Lattes2Orcid**에서 원하는 다른 제스처로 설정할 수 있습니다.

## 5. 단계별 사용 방법

1. CNPq Lattes 플랫폼에서 본인의 Lattes Curriculum XML을 내보내 컴퓨터에 저장합니다(예: `4629884576807167.xml`).
2. **NVDA+Shift+Alt+L**을 누릅니다. 파일 선택 대화 상자가 열립니다.
3. XML 파일을 선택하고 **Enter**를 누릅니다.
4. 추가 기능이 `Lattes를 ORCID로 변환하는 중...`이라고 안내하며 백그라운드에서 작업을 진행합니다.
5. 작업이 완료되면 **XML과 같은 폴더에** 세 가지 파일이 생성됩니다:

| 파일 | 내용 |
|---|---|
| `<이름>_publicacoes.bib` | 출판물이 담긴 BibTeX(ORCID Works에서 가져오기) |
| `<이름>_orcid_afiliacoes.xml` | Education 및 Employment가 담긴 ORCID 3.0 XML |
| `<이름>_guia_orcid.html` | 수동 입력을 위한 접근 가능한 HTML 가이드 |

6. NVDA가 `완료: 출판물 N건, 소속 M건.`이라고 안내한 뒤 항목 수와 각 파일의 경로가 담긴 보고서를 표시하며 폴더를 열지 묻습니다. **예**를 선택하면 Windows 탐색기에서 폴더가 열립니다.

### 5.1 실제 이력서 변환 예시

XML 파일 `4629884576807167.xml`(출판물 7건, 학력 6건, 경력 8건)을 변환하면 추가 기능은 다음 파일들을 생성합니다:

- `4629884576807167_publicacoes.bib` — BibTeX 항목 7건(`@article`, `@inproceedings`, `@incollection`, `@mastersthesis`...);
- `4629884576807167_orcid_afiliacoes.xml` — 학력 6건 및 경력 8건;
- `4629884576807167_guia_orcid.html` — 동일한 데이터가 담긴 가이드.

> **팁.** HTML 가이드에는 해당 `.bib` 파일의 이름(예: `4629884576807167_publicacoes.bib`)이 명시되어 있으므로, ORCID에서 어떤 파일을 선택해야 할지 헷갈릴 염려가 없습니다.

### 5.2 BibTeX로 변환되는 항목

| Lattes 연구 성과 | BibTeX 유형 |
|---|---|
| 학술지 논문 | `@article` |
| 학술대회 발표 논문(프로시딩) | `@inproceedings` |
| 도서 챕터 | `@incollection` |
| 단행본 | `@book` |
| 신문/잡지 기고문 | `@article` |
| 박사 / 석사 학위 논문 | `@phdthesis` / `@mastersthesis` |

각 항목에는 제목, 연도, 저자(`성, 이름` 형식으로 변환), 학술지/도서명(journal/booktitle), 권(volume), 호(number: 분책 또는 시리즈), 페이지, ISSN, DOI, URL 및 비고(ISBN, 날짜 또는 성격 — 정보가 있는 경우)가 포함됩니다.

> **참고.** 서지적 연구 성과만 변환됩니다. 기술적 성과(소프트웨어, 특허, 제품)는 이 버전에 포함되지 않습니다.

### 5.3 ORCID XML 및 HTML 가이드에 포함되는 항목

- **Education:** 학사, 전문 과정(전문화), 석사, 박사, 박사후 과정, 전문 석사 — 기관, 과정, 시작 연도 및 종료 연도 포함(진행 중인 경우 종료 연도는 비어 있음).
- **Employment:** 기관 및 직책(Lattes 입력 필드 `OUTRO-ENQUADRAMENTO-FUNCIONAL-INFORMADO`, `ENQUADRAMENTO-FUNCIONAL`, `OUTRO-VINCULO-INFORMADO`, `TIPO-DE-VINCULO`가 이 순서대로 사용되며, `LIVRE`와 같은 Lattes 센티널 값은 무시됩니다).

> **참고.** ORCID **웹 인터페이스**에서는 Education 및 Employment에 대한 XML 가져오기를 지원하지 않습니다. **HTML 가이드**를 사용하여 수동으로 입력하세요 — 가이드에는 각 항목이 Organization, Department, Degree/Role, Start 및 End로 정리되어 있어 바로 복사하여 붙여넣을 수 있습니다. XML 파일은 ORCID API 및 구조화된 참고 자료 용도로 제공됩니다.

## 6. 설정

별도의 설정 패널은 없으며, 추가 기능에 구성할 옵션도 없습니다. 단축키는 **NVDA 메뉴 → 환경 설정 → 입력 제스처 → Lattes2Orcid**에서 변경할 수 있습니다.

## 7. 개인정보 보호

이 추가 기능은 오프라인으로 동작합니다. 사용자가 선택한 XML 파일만 읽고 그 옆에 세 개의 파일을 생성합니다. 인터넷에 연결하지 않으며 데이터를 외부로 전송하지 않습니다.

## 8. 문제 해결

- **"Lattes XML 파일을 선택하세요"** — 대화 상자가 비어 있는 상태로 열렸습니다. XML 파일이 디스크에 저장되어 있는지 확인하세요.
- **"XML에서 항목을 찾을 수 없습니다."** — 파일이 Lattes Curriculum XML이 아니거나 서지적 연구 성과/소속 정보가 없습니다. Lattes 플랫폼에서 올바르게 내보냈는지 확인하세요.
- **"변환 오류가 발생했습니다. 로그를 확인하세요."** — XML 파일이 손상되었거나 폴더에 쓰기 권한이 없습니다. NVDA 로그(**NVDA 메뉴 → 도구 → 로그 보기**)에서 자세한 내용을 확인하세요.
- **"이 모드에서는 디스크에 쓸 수 없습니다."** — NVDA가 보안 모드이거나 현재 구성에서 쓰기 작업을 수행할 수 없습니다. 일반 세션에서 실행하세요.
- **단축키가 반응하지 않는 경우** — **입력 제스처**에서 제스처를 확인하고 추가 기능이 활성화되어 있는지 확인하세요.
- **ORCID에서 항목이 "기타 저작물(other works)"로 표시되는 경우** — 바로 이 문제를 해결하기 위한 추가 기능입니다. `.bib` 파일은 **Works**에서만 가져오고, Education/Employment는 HTML 가이드를 사용해 수동으로 입력하세요.

## 9. 버전 기록

### 1.0.0

- 최초 릴리스.
- Lattes XML을 BibTeX(출판물), ORCID 3.0 XML(학력/경력) 및 접근 가능한 HTML 가이드로 변환.
- ISSN 및 DOI 처리, Lattes 센티널 필터링, 박사후 과정 및 전문 석사 지원.
- 인터페이스 및 매뉴얼 17개 언어 번역.

## 10. 라이선스

GPL v2 — NVDA와 동일한 라이선스입니다.

## 11. 크레딧

- 작성자: Melhym Quemel — <mpquemel@gmail.com>
