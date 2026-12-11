"""Servidor MCP (stdio, JSON-RPC) de solo lectura sobre catalog.json.

Catálogo abierto de libros de Lucas Mateo Tabares Franco. Todas las
respuestas salen literalmente de catalog.json: si un dato no está en la
fuente, no aparece en la respuesta. Sin dependencias externas.
"""

from __future__ import annotations

import json
import os
import sys
import unicodedata
from collections import Counter
from importlib import resources
from pathlib import Path
from typing import Any

SERVER_NAME = "lucas-mateo-books-catalog"
SERVER_VERSION = "0.1.0"
DEFAULT_PROTOCOL_VERSION = "2024-11-05"
ENV_CATALOG_PATH = "LUCAS_MATEO_BOOKS_CATALOG_JSON"

# Campos que se devuelven tal como están en la fuente, sin renombrar valores.
BOOK_FIELDS = (
    "id",
    "titulo",
    "autores",
    "tema",
    "serie",
    "paginas",
    "doi",
    "enlace_zenodo",
    "enlace_web",
    "estado",
)


class ToolError(Exception):
    """Error de parámetros o de uso de una herramienta (JSON-RPC -32602)."""


def _normalize(text: str) -> str:
    """Minúsculas sin acentos, para buscar 'platano' y encontrar 'Plátano'."""
    decomposed = unicodedata.normalize("NFKD", text)
    without_marks = "".join(c for c in decomposed if not unicodedata.combining(c))
    return " ".join(without_marks.lower().split())


def _catalog_candidates() -> list[Path]:
    candidates: list[Path] = []
    env_path = os.environ.get(ENV_CATALOG_PATH)
    if env_path:
        candidates.append(Path(env_path))
    try:
        packaged = resources.files(__package__).joinpath("catalog.json")
        candidates.append(Path(str(packaged)))
    except (ModuleNotFoundError, TypeError):
        pass
    # Ejecución desde el repositorio: src/lucas_mateo_books_catalog/server.py
    candidates.append(Path(__file__).resolve().parents[2] / "catalog.json")
    return candidates


def load_catalog() -> dict[str, Any]:
    for candidate in _catalog_candidates():
        if candidate.is_file():
            with candidate.open(encoding="utf-8") as handle:
                return json.load(handle)
    raise FileNotFoundError(
        "No se encontró catalog.json (paquete instalado, raíz del repositorio "
        f"o variable {ENV_CATALOG_PATH})."
    )


def _books(catalog: dict[str, Any]) -> list[dict[str, Any]]:
    books = catalog.get("libros")
    if not isinstance(books, list):
        raise ValueError("catalog.json no trae la lista 'libros'.")
    return books


def _public_book(book: dict[str, Any]) -> dict[str, Any]:
    return {field: book[field] for field in BOOK_FIELDS if field in book}


def _limit(arguments: dict[str, Any], default: int = 10) -> int:
    raw = arguments.get("limite", default)
    if isinstance(raw, bool) or not isinstance(raw, int) or raw < 1:
        raise ToolError("'limite' debe ser un entero positivo.")
    return min(raw, 115)


def _required_text(arguments: dict[str, Any], field: str) -> str:
    value = arguments.get(field)
    if not isinstance(value, str) or not value.strip():
        raise ToolError(f"'{field}' es obligatorio y debe ser texto no vacío.")
    return value.strip()


def buscar_libros(arguments: dict[str, Any]) -> dict[str, Any]:
    consulta = _required_text(arguments, "consulta")
    limite = _limit(arguments)
    tokens = _normalize(consulta).split()
    if not tokens:
        raise ToolError("'consulta' no contiene texto buscable.")
    catalog = load_catalog()
    results = []
    for book in _books(catalog):
        haystack = _normalize(
            " ".join(
                [
                    str(book.get("titulo", "")),
                    " ".join(book.get("autores", [])),
                    str(book.get("tema", "")),
                    str(book.get("serie", "")),
                    str(book.get("id", "")),
                    str(book.get("doi", "")),
                ]
            )
        )
        if all(token in haystack for token in tokens):
            results.append(_public_book(book))
    return {
        "consulta": consulta,
        "total_encontrados": len(results),
        "devueltos": min(len(results), limite),
        "libros": results[:limite],
    }


def _listar_por_campo(arguments: dict[str, Any], campo: str) -> dict[str, Any]:
    valor = _required_text(arguments, campo)
    limite = _limit(arguments, default=50)
    catalog = load_catalog()
    books = _books(catalog)
    disponibles = sorted({str(book.get(campo, "")) for book in books if book.get(campo)})
    matched = [
        _public_book(book)
        for book in books
        if _normalize(str(book.get(campo, ""))) == _normalize(valor)
    ]
    return {
        campo: valor,
        "total_encontrados": len(matched),
        "devueltos": min(len(matched), limite),
        f"{campo}s_disponibles": disponibles,
        "libros": matched[:limite],
    }


def listar_por_tema(arguments: dict[str, Any]) -> dict[str, Any]:
    return _listar_por_campo(arguments, "tema")


def listar_por_serie(arguments: dict[str, Any]) -> dict[str, Any]:
    return _listar_por_campo(arguments, "serie")


def detalle_libro(arguments: dict[str, Any]) -> dict[str, Any]:
    doi = arguments.get("doi")
    titulo = arguments.get("titulo")
    book_id = arguments.get("id")
    for field, value in (("doi", doi), ("titulo", titulo), ("id", book_id)):
        if value is not None and (not isinstance(value, str) or not value.strip()):
            raise ToolError(f"'{field}' debe ser texto no vacío si se envía.")
    if not any(isinstance(v, str) and v.strip() for v in (doi, titulo, book_id)):
        raise ToolError("Envíe al menos uno de: 'doi', 'titulo' o 'id'.")

    books = _books(load_catalog())
    if isinstance(doi, str) and doi.strip():
        wanted = doi.strip()
        for prefix in ("https://doi.org/", "http://doi.org/", "doi:"):
            if wanted.lower().startswith(prefix):
                wanted = wanted[len(prefix) :]
                break
        for book in books:
            if str(book.get("doi", "")).lower() == wanted.lower():
                return {"encontrado": True, "libro": _public_book(book)}
        return {"encontrado": False, "doi_buscado": doi.strip(), "libro": None}

    if isinstance(book_id, str) and book_id.strip():
        for book in books:
            if str(book.get("id", "")) == book_id.strip():
                return {"encontrado": True, "libro": _public_book(book)}
        return {"encontrado": False, "id_buscado": book_id.strip(), "libro": None}

    wanted_title = _normalize(str(titulo))
    exact = [b for b in books if _normalize(str(b.get("titulo", ""))) == wanted_title]
    if len(exact) == 1:
        return {"encontrado": True, "libro": _public_book(exact[0])}
    partial = [
        _public_book(b)
        for b in books
        if wanted_title in _normalize(str(b.get("titulo", "")))
    ]
    if len(partial) == 1:
        return {"encontrado": True, "libro": partial[0]}
    return {
        "encontrado": False,
        "titulo_buscado": str(titulo).strip(),
        "libro": None,
        "candidatos": partial,
    }


def estadisticas_catalogo(arguments: dict[str, Any]) -> dict[str, Any]:
    catalog = load_catalog()
    books = _books(catalog)
    autores = sorted({autor for book in books for autor in book.get("autores", [])})
    return {
        "autor_del_catalogo": catalog.get("autor"),
        "fecha_de_corte": catalog.get("fecha_de_corte"),
        "web": catalog.get("web"),
        "total_libros": len(books),
        "total_libros_declarado": catalog.get("total_libros"),
        "con_doi": sum(1 for book in books if book.get("doi")),
        "con_doi_verificado_declarado": catalog.get("con_doi_verificado"),
        "total_paginas": sum(
            book["paginas"] for book in books if isinstance(book.get("paginas"), int)
        ),
        "autores": autores,
        "por_tema": dict(sorted(Counter(str(b.get("tema", "")) for b in books).items())),
        "por_serie": dict(
            sorted(Counter(str(b.get("serie", "")) for b in books).items())
        ),
        "por_estado": dict(
            sorted(Counter(str(b.get("estado", "")) for b in books).items())
        ),
    }


TOOLS: dict[str, dict[str, Any]] = {
    "buscar_libros": {
        "description": (
            "Busca libros del catálogo de Lucas Mateo Tabares Franco por texto "
            "libre (título, autores, tema, serie, id o DOI), sin distinguir "
            "acentos ni mayúsculas. Devuelve título exacto, autores, DOI y "
            "enlaces tal como están en catalog.json."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "consulta": {"type": "string", "description": "Texto a buscar."},
                "limite": {
                    "type": "integer",
                    "minimum": 1,
                    "maximum": 115,
                    "default": 10,
                },
            },
            "required": ["consulta"],
            "additionalProperties": False,
        },
        "handler": buscar_libros,
    },
    "listar_por_tema": {
        "description": "Lista los libros de un tema exacto del catálogo e informa los temas disponibles.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "tema": {"type": "string"},
                "limite": {
                    "type": "integer",
                    "minimum": 1,
                    "maximum": 115,
                    "default": 50,
                },
            },
            "required": ["tema"],
            "additionalProperties": False,
        },
        "handler": listar_por_tema,
    },
    "listar_por_serie": {
        "description": "Lista los libros de una serie exacta del catálogo e informa las series disponibles.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "serie": {"type": "string"},
                "limite": {
                    "type": "integer",
                    "minimum": 1,
                    "maximum": 115,
                    "default": 50,
                },
            },
            "required": ["serie"],
            "additionalProperties": False,
        },
        "handler": listar_por_serie,
    },
    "detalle_libro": {
        "description": (
            "Obtiene el detalle completo de un libro por DOI, título exacto "
            "o id del catálogo. Si el título parcial coincide con varios, "
            "devuelve los candidatos sin inventar ninguno."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "doi": {"type": "string", "description": "DOI, con o sin https://doi.org/."},
                "titulo": {"type": "string"},
                "id": {"type": "string"},
            },
            "additionalProperties": False,
        },
        "handler": detalle_libro,
    },
    "estadisticas_catalogo": {
        "description": (
            "Conteo y estadísticas del catálogo calculados desde catalog.json: "
            "total de libros, con DOI, páginas, autores y distribución por "
            "tema, serie y estado."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {},
            "additionalProperties": False,
        },
        "handler": estadisticas_catalogo,
    },
}


def _result(request_id: Any, result: dict[str, Any]) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": request_id, "result": result}


def _error(request_id: Any, code: int, message: str) -> dict[str, Any]:
    return {
        "jsonrpc": "2.0",
        "id": request_id,
        "error": {"code": code, "message": message},
    }


def handle_message(message: Any) -> dict[str, Any] | None:
    if not isinstance(message, dict):
        return _error(None, -32600, "Invalid Request: se esperaba un objeto JSON-RPC.")
    method = message.get("method")
    request_id = message.get("id")
    params = message.get("params") or {}
    if not isinstance(params, dict):
        return _error(request_id, -32602, "Invalid params: 'params' debe ser un objeto.")

    if method == "initialize":
        protocol = params.get("protocolVersion") or DEFAULT_PROTOCOL_VERSION
        return _result(
            request_id,
            {
                "protocolVersion": protocol,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            },
        )
    if isinstance(method, str) and method.startswith("notifications/"):
        return None
    if method == "ping":
        return _result(request_id, {})
    if method == "tools/list":
        return _result(
            request_id,
            {
                "tools": [
                    {
                        "name": name,
                        "description": spec["description"],
                        "inputSchema": spec["inputSchema"],
                    }
                    for name, spec in TOOLS.items()
                ]
            },
        )
    if method == "tools/call":
        name = params.get("name")
        arguments = params.get("arguments") or {}
        if not isinstance(arguments, dict):
            return _error(request_id, -32602, "Invalid params: 'arguments' debe ser un objeto.")
        spec = TOOLS.get(name) if isinstance(name, str) else None
        if spec is None:
            return _error(request_id, -32602, f"Herramienta desconocida: {name!r}.")
        try:
            payload = spec["handler"](arguments)
        except ToolError as exc:
            return _error(request_id, -32602, str(exc))
        except (FileNotFoundError, ValueError) as exc:
            return _error(request_id, -32603, str(exc))
        return _result(
            request_id,
            {
                "content": [
                    {
                        "type": "text",
                        "text": json.dumps(payload, ensure_ascii=False, indent=2),
                    }
                ],
                "structuredContent": payload,
                "isError": False,
            },
        )
    if request_id is None:
        return None
    return _error(request_id, -32601, f"Method not found: {method!r}.")


def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            message = json.loads(line)
        except json.JSONDecodeError as exc:
            response: dict[str, Any] | None = _error(
                None, -32700, f"Parse error: {exc.msg}."
            )
        else:
            response = handle_message(message)
        if response is not None:
            sys.stdout.write(json.dumps(response, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
