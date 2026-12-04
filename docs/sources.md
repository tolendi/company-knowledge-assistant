# Knowledge Base Sources

## 1. Corpus Overview

- Domain: HR and labor relations.
- Country: Republic of Kazakhstan.
- Language: Russian.
- Document format: PDF.
- Number of documents: 10.
- Source: Adilet Legal Information System.
- Download date: 2026-12-03.
- Local directory: data/raw/
- Corpus version: 1.0.

## 2. Document Registry

| ID | Filename | Document | Source |
|---|---|---|---|
| DOC-01 | 01_labor_code.pdf | Трудовой кодекс Республики Казахстан | [Adilet](https://adilet.zan.kz/rus/docs/K1500000414) |
| DOC-02 | 02_personal_data.pdf | О персональных данных и их защите | [Adilet](https://adilet.zan.kz/rus/docs/Z1300000094) |
| DOC-03 | 03_employment_records.pdf | Правила ведения и хранения трудовых книжек | [Adilet](https://adilet.zan.kz/rus/docs/V1500012621) |
| DOC-04 | 04_employment_contracts.pdf | Правила представления и получения сведений о трудовом договоре в ЕСУТД | [Adilet](https://adilet.zan.kz/rus/docs/V2000021173) |
| DOC-05 | 05_average_salary.pdf | Единые правила исчисления средней заработной платы | [Adilet](https://adilet.zan.kz/rus/docs/V1500012533) |
| DOC-06 | 06_sick_leave.pdf | Правила назначения и выплаты социального пособия по временной нетрудоспособности | [Adilet](https://adilet.zan.kz/rus/docs/V1500012521) |
| DOC-07 | 07_safety_training.pdf | Правила обучения и инструктажа по безопасности и охране труда | [Adilet](https://adilet.zan.kz/rus/docs/V1500012665) |
| DOC-08 | 08_safety_instructions.pdf | Правила разработки и пересмотра инструкций по охране труда | [Adilet](https://adilet.zan.kz/rus/docs/V1500012534) |
| DOC-09 | 09_safety_management.pdf | Типовое положение о системе управления охраной труда | [Adilet](https://adilet.zan.kz/rus/docs/V2000021140) |
| DOC-10 | 10_personal_data_processing.pdf | Правила сбора и обработки персональных данных | [Adilet](https://adilet.zan.kz/rus/docs/V2000021498) |

## 3. Usage Rights

The corpus consists of publicly available official legal
documents of the Republic of Kazakhstan.

According to Article 8 of the Law of the Republic of Kazakhstan
"On Copyright and Related Rights", official legal documents
are not subject to copyright protection.

Legal reference:
https://adilet.zan.kz/rus/docs/Z960000006_

Original PDF files are stored locally and excluded from
the Git repository.

## 4. Corpus Setup

To prepare the knowledge base:

1. Open each source URL listed in the document registry.
2. Download the Russian-language PDF version.
3. Rename the file according to the registry.
4. Place the file in data/raw/.
5. Verify that the document contains an accessible text layer.

## 5. Document Processing Requirements

- Preserve original PDF files.
- Extract document text and page numbers.
- Maintain source attribution.
- Do not use OCR.
- Report document extraction errors.

## 6. Corpus Limitations

- The corpus represents documents downloaded on 2026-12-03.
- Source documents may be amended or replaced over time.
- Downloading documents later may produce different versions.
- Automatic legislative updates are outside the MVP scope.
- The corpus is limited to 10 selected documents.
- The assistant is intended for educational and demonstration
  purposes, not professional legal advice.
- Text extraction quality will be verified during Stage 2.
