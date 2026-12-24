# Attendance Report OCR Pipeline

A Python pipeline that turns scanned Hebrew attendance PDFs into structured data:
image preprocessing with OpenCV, Hebrew/English OCR with Tesseract, automatic
document classification, parsing into typed objects, and rendering to HTML and PDF.

> **Note on the data:** this is a portfolio project. The transformation step
> deliberately shifts times and fills in missing rows in order to demonstrate the
> Strategy and Decorator patterns. The output is modified sample data. It is not a
> real attendance record and must not be used for payroll or reporting.

## What it demonstrates

- **Image processing:** PDF pages rendered at 400 DPI, converted to grayscale and
  binarized with Otsu thresholding before OCR
- **Hebrew OCR:** Tesseract with combined `heb+eng` language data
- **Document classification:** keyword scoring that routes each file to the right parser
- **Clean design:** Template Method, Strategy and Decorator patterns
- **Delivery:** Docker image with all system dependencies, plus unit and integration tests

## Pipeline

```
PDF file
  |
  v
PDFToTextExtractor      PDF -> image -> grayscale -> Otsu threshold -> OCR
  |
  v
DocumentClassifier      keyword scoring -> type "A" or "N"
  |
  v
ParserA / ParserB       raw text -> AttendanceReport objects
  |
  v
TransformationService   demo step: produces modified sample data
  |
  v
RendererA / RendererN   HTML -> PDF
```

## Supported layouts

| Type | Layout |
|---|---|
| A | Daily table with location, break and 100% / 125% / 150% hour columns |
| N | Monthly employee card with hourly rate and total payment |

## Design patterns

- **Template Method:** the base parser and base renderer define the algorithm, and
  subclasses supply the layout-specific steps.
- **Strategy:** `TransformationService` looks up a strategy by report type, so a new
  type needs one new class and one registry entry.
- **Decorator:** `ValidatingStrategyDecorator` wraps a strategy and checks each row.
  If validation fails, the service keeps the original row.

## The transformation step

- Entry and exit times shift by up to 5 minutes, deterministically, based on the date
- Type A: overtime split into 100% / 125% / 150%, and missing locations filled in
- Type N: missing rows filled with the report's average hours, and the hourly rate
  derived from a fixed example salary

## Running

Requirements: Python 3.11, Tesseract with the Hebrew language pack, Poppler, wkhtmltopdf.

```bash
pip install -r requirements.txt
python main.py
```

`main.py` reads the PDF files listed at the bottom of the file from a local
`Repositories/` folder and writes the results to `output/`. The input PDFs are not
included in this repository. Example results are in `samples/`.

## Tests

```bash
pip install pytest
pytest tests/test_pipeline.py      # unit tests, no input files needed
pytest tests/test_integration.py   # needs the input PDFs in Repositories/
```

## Project structure

```
Entities/        attendance data classes
Services/        OCR, classification, parsers, transformation service
  strategies/    transformation strategies and the validating decorator
  renderers/     HTML and PDF renderers
samples/         example output (modified data)
tests/           unit and integration tests
main.py          entry point
```
