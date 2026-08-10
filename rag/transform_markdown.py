import os
from typing import Optional, Union

import PyPDF2
import pypandoc
from langchain_community.document_loaders import PyPDFLoader


def _normalize_source_file(source_file: Optional[Union[str, os.PathLike]], *, label: str) -> str:
    if source_file is None or str(source_file).strip() == "":
        raise ValueError(f"{label} is required and cannot be empty.")

    normalized_path = os.path.abspath(os.path.expanduser(str(source_file)))
    if not os.path.exists(normalized_path):
        raise FileNotFoundError(f"{label} is not a valid path: {source_file}")
    if not os.path.isfile(normalized_path):
        raise ValueError(f"{label} is not a valid file path: {source_file}")
    return normalized_path


def _normalize_target_path(target_path: Optional[Union[str, os.PathLike]], *, source_file: str) -> Optional[str]:
    if target_path is None:
        return None

    normalized_path = os.path.abspath(os.path.expanduser(str(target_path)))
    parent_dir = os.path.dirname(normalized_path)
    if parent_dir and not os.path.exists(parent_dir):
        os.makedirs(parent_dir, exist_ok=True)
    return normalized_path


def _convert_file_to_markdown(
    source_file: Optional[Union[str, os.PathLike]],
    *,
    source_format: str,
    target_path: Optional[Union[str, os.PathLike]] = None,
    legacy_path_name: Optional[str] = None,
    label: str = "source_file",
) -> str:
    resolved_source = source_file
    if resolved_source is None and legacy_path_name is not None:
        resolved_source = legacy_path_name

    if resolved_source is None:
        raise ValueError(f"{label} is required.")

    normalized_source = _normalize_source_file(resolved_source, label=label)
    normalized_target_path = _normalize_target_path(target_path, source_file=normalized_source)

    output = pypandoc.convert_file(
        source_file=normalized_source,
        to='md',
        format=source_format,
        extra_args=['--wrap=none'],
    )

    if output and normalized_target_path:
        with open(normalized_target_path, 'w', encoding='utf-8') as f:
            f.write(output)
    return output


def pdf_to_markdown(
    source_file: Optional[Union[str, os.PathLike]] = None,
    target_path: Optional[Union[str, os.PathLike]] = None,
    pdf_path: Optional[Union[str, os.PathLike]] = None,
) -> str:
    """
    Convert a PDF file to Markdown format.

    Args:
        source_file (str, optional): The path to the PDF file.
        target_path (str, optional): The path to save the converted Markdown file.
        pdf_path (str, optional): Backward-compatible alias for the PDF source file.

    Returns:
        str: The converted Markdown content.
    """
    loader = PyPDFLoader(
        file_path=pdf_path,
        mode="page"
    )
    pdf_document = loader.load()
    texts = ""
    for page in pdf_document.pages:
        text = page.extract_text().strip() if page.extract_text() else ""
        if text:
            texts += text + "\n"

    with open(target_path, "w", encoding="utf-8") as temp_file:
        temp_file.write(texts)
        


def docx_to_markdown(
    source_file: Optional[Union[str, os.PathLike]] = None,
    docx_path: Optional[Union[str, os.PathLike]] = None,
) -> str:
    """
    Convert a DOCX file to Markdown format.
    """
    return _convert_file_to_markdown(
        source_file,
        source_format='docx',
        legacy_path_name=docx_path,
        label='source_file',
    )


def html_to_markdown(
    source_file: Optional[Union[str, os.PathLike]] = None,
    html_path: Optional[Union[str, os.PathLike]] = None,
) -> str:
    """
    Convert an HTML file to Markdown format.
    """
    return _convert_file_to_markdown(
        source_file,
        source_format='html',
        legacy_path_name=html_path,
        label='source_file',
    )


def txt_to_markdown(
    source_file: Optional[Union[str, os.PathLike]] = None,
    txt_path: Optional[Union[str, os.PathLike]] = None,
) -> str:
    """
    Convert a TXT file to Markdown format.
    """
    return _convert_file_to_markdown(
        source_file,
        source_format='plain',
        legacy_path_name=txt_path,
        label='source_file',
    )


def excel_to_markdown(
    source_file: Optional[Union[str, os.PathLike]] = None,
    excel_path: Optional[Union[str, os.PathLike]] = None,
) -> str:
    """
    Convert an Excel file to Markdown format.
    """
    return _convert_file_to_markdown(
        source_file,
        source_format='xls',
        legacy_path_name=excel_path,
        label='source_file',
    )


def csv_to_markdown(
    source_file: Optional[Union[str, os.PathLike]] = None,
    csv_path: Optional[Union[str, os.PathLike]] = None,
) -> str:
    """
    Convert a CSV file to Markdown format.
    """
    return _convert_file_to_markdown(
        source_file,
        source_format='csv',
        legacy_path_name=csv_path,
        label='source_file',
    )


def json_to_markdown(
    source_file: Optional[Union[str, os.PathLike]] = None,
    json_path: Optional[Union[str, os.PathLike]] = None,
) -> str:
    """
    Convert a JSON file to Markdown format.
    """
    return _convert_file_to_markdown(
        source_file,
        source_format='json',
        legacy_path_name=json_path,
        label='source_file',
    )


def xml_to_markdown(
    source_file: Optional[Union[str, os.PathLike]] = None,
    xml_path: Optional[Union[str, os.PathLike]] = None,
) -> str:
    """
    Convert an XML file to Markdown format.
    """
    return _convert_file_to_markdown(
        source_file,
        source_format='xml',
        legacy_path_name=xml_path,
        label='source_file',
    )


def ppt_to_markdown(
    source_file: Optional[Union[str, os.PathLike]] = None,
    ppt_path: Optional[Union[str, os.PathLike]] = None,
) -> str:
    """
    Convert a PowerPoint file to Markdown format.
    """
    return _convert_file_to_markdown(
        source_file,
        source_format='pptx',
        legacy_path_name=ppt_path,
        label='source_file',
    )


if __name__ == "__main__":
    pdf_path = "./rag/test/RAG.pdf"
    target_path = "rag/test/RAG.md"
    print(pdf_to_markdown(source_file=pdf_path, target_path=target_path))

