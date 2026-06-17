import os
import sys
import argparse

current_dir = os.path.dirname(os.path.abspath(__file__))
services_path = os.path.join(current_dir, "Services")
sys.path.insert(0, services_path)
sys.path.insert(0, current_dir)

from Services.transform import PDFToTextExtractor
from Services.clasification import DocumentClassifier
from Services.parser_A import ParserA
from Services.parser_B import ParserB
from Services.strategies.strategy_A import TypeATransformationStrategy
from Services.strategies.startegy_B import TypeNTransformationStrategy
from Services.strategies.strategy_decorator import ValidatingStrategyDecorator
from Services.transformation_service import TransformationService
from Services.renderers.renderer_A import RendererA
from Services.renderers.renderer_B import RendererN


def build_registry(output_dir: str) -> dict:
    return {
        "A": ValidatingStrategyDecorator(TypeATransformationStrategy()),
        "N": ValidatingStrategyDecorator(TypeNTransformationStrategy()),
    }


def run_pipeline(pdf_path: str, output_dir: str):
    if not os.path.exists(pdf_path):
        print(f"Error: file {pdf_path} not found")
        return

    os.makedirs(output_dir, exist_ok=True)

    print(f"--- Starting pipeline for: {pdf_path} ---")

    # Step 1: OCR
    extractor = PDFToTextExtractor()
    raw_text = extractor.process_pdf(pdf_path)

    # Step 2: Classify
    classifier = DocumentClassifier()
    doc_type = classifier.classify(raw_text)
    print(f"Detected report type: {doc_type}")

    # Step 3: Parse
    parser = ParserA() if doc_type == "A" else ParserB()
    report = parser.parse(raw_text)
    print(f"Parsed {len(report.rows)} rows")

    # Step 4: Transform
    registry = build_registry(output_dir)
    service = TransformationService(strategy_registry=registry)
    transformed_report = service.transform(report)
    print(f"Transformed {len(transformed_report.rows)} rows")

    # Step 5: Render
    renderer = RendererA(output_dir) if doc_type == "A" else RendererN(output_dir)
    html_path, pdf_path_out = renderer.render(transformed_report)

    print(f"--- Done ---")
    print(f"HTML: {html_path}")
    print(f"PDF:  {pdf_path_out}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Process attendance report PDF")
    parser.add_argument("input_file", help="Path to the input PDF file")
    parser.add_argument("-o", "--output", required=True, help="Output directory for generated files")
    
    args = parser.parse_args()
    run_pipeline(args.input_file, args.output)