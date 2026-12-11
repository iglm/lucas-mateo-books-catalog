"""Pruebas del servidor MCP contra el catalog.json real del repositorio."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = Path(os.environ.get("LUCAS_MATEO_BOOKS_CATALOG_JSON", REPO_ROOT / "catalog.json"))
sys.path.insert(0, str(REPO_ROOT / "src"))
os.environ.setdefault("LUCAS_MATEO_BOOKS_CATALOG_JSON", str(CATALOG_PATH))

from lucas_mateo_books_catalog import server  # noqa: E402


def load_source() -> dict:
    with CATALOG_PATH.open(encoding="utf-8") as handle:
        return json.load(handle)


def call_tool(name: str, arguments: dict) -> dict:
    response = server.handle_message(
        {
            "jsonrpc": "2.0",
            "id": 99,
            "method": "tools/call",
            "params": {"name": name, "arguments": arguments},
        }
    )
    assert response is not None
    return response


class CatalogDataTests(unittest.TestCase):
    def test_counts_match_source_declaration(self) -> None:
        source = load_source()
        self.assertEqual(len(source["libros"]), source["total_libros"])
        stats = server.estadisticas_catalogo({})
        self.assertEqual(stats["total_libros"], source["total_libros"])
        self.assertEqual(stats["con_doi"], source["con_doi_verificado"])
        self.assertEqual(sum(stats["por_tema"].values()), source["total_libros"])


class ToolTests(unittest.TestCase):
    def test_search_known_book_matches_catalog_exactly(self) -> None:
        source = load_source()
        expected = next(
            book for book in source["libros"] if book["doi"] == "10.5281/zenodo.24721328"
        )
        result = server.buscar_libros({"consulta": "platano banano musaceas"})
        self.assertGreaterEqual(result["total_encontrados"], 1)
        found = next(
            book for book in result["libros"] if book["doi"] == expected["doi"]
        )
        self.assertEqual(found["titulo"], expected["titulo"])
        self.assertEqual(found["autores"], expected["autores"])
        self.assertEqual(found["enlace_zenodo"], expected["enlace_zenodo"])
        self.assertEqual(found["paginas"], expected["paginas"])

    def test_search_without_results(self) -> None:
        result = server.buscar_libros({"consulta": "zzzqqqxxxnada"})
        self.assertEqual(result["total_encontrados"], 0)
        self.assertEqual(result["libros"], [])

    def test_detail_by_doi_with_url_prefix(self) -> None:
        source = load_source()
        expected = source["libros"][0]
        result = server.detalle_libro(
            {"doi": f"https://doi.org/{expected['doi']}"}
        )
        self.assertTrue(result["encontrado"])
        self.assertEqual(result["libro"]["titulo"], expected["titulo"])
        self.assertEqual(result["libro"]["autores"], expected["autores"])

    def test_detail_unknown_doi(self) -> None:
        result = server.detalle_libro({"doi": "10.5281/zenodo.00000000"})
        self.assertFalse(result["encontrado"])
        self.assertIsNone(result["libro"])

    def test_list_by_topic_and_series(self) -> None:
        source = load_source()
        tema = source["libros"][0]["tema"]
        expected = sum(1 for book in source["libros"] if book["tema"] == tema)
        result = server.listar_por_tema({"tema": tema})
        self.assertEqual(result["total_encontrados"], expected)
        self.assertIn(tema, result["temas_disponibles"])

        serie = source["libros"][0]["serie"]
        expected_serie = sum(
            1 for book in source["libros"] if book["serie"] == serie
        )
        result_serie = server.listar_por_serie({"serie": serie})
        self.assertEqual(result_serie["total_encontrados"], expected_serie)


class ProtocolTests(unittest.TestCase):
    def test_initialize_and_tools_list(self) -> None:
        init = server.handle_message(
            {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {"protocolVersion": "2024-11-05"},
            }
        )
        self.assertEqual(init["result"]["serverInfo"]["name"], server.SERVER_NAME)
        self.assertIn("tools", init["result"]["capabilities"])

        listed = server.handle_message(
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}
        )
        names = {tool["name"] for tool in listed["result"]["tools"]}
        self.assertEqual(
            names,
            {
                "buscar_libros",
                "listar_por_tema",
                "listar_por_serie",
                "detalle_libro",
                "estadisticas_catalogo",
            },
        )

    def test_unknown_tool_and_bad_params_are_errors(self) -> None:
        unknown = call_tool("no_existe", {})
        self.assertEqual(unknown["error"]["code"], -32602)
        bad = call_tool("buscar_libros", {})
        self.assertEqual(bad["error"]["code"], -32602)
        unknown_method = server.handle_message(
            {"jsonrpc": "2.0", "id": 3, "method": "metodo/inventado", "params": {}}
        )
        self.assertEqual(unknown_method["error"]["code"], -32601)

    def test_stdio_handshake_end_to_end(self) -> None:
        env = dict(os.environ)
        env["PYTHONPATH"] = str(REPO_ROOT / "src")
        env["LUCAS_MATEO_BOOKS_CATALOG_JSON"] = str(CATALOG_PATH)
        requests = "\n".join(
            json.dumps(message)
            for message in [
                {
                    "jsonrpc": "2.0",
                    "id": 1,
                    "method": "initialize",
                    "params": {"protocolVersion": "2024-11-05"},
                },
                {"jsonrpc": "2.0", "method": "notifications/initialized"},
                {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
                {
                    "jsonrpc": "2.0",
                    "id": 3,
                    "method": "tools/call",
                    "params": {
                        "name": "detalle_libro",
                        "arguments": {"doi": "10.5281/zenodo.24721328"},
                    },
                },
            ]
        )
        completed = subprocess.run(
            [sys.executable, "-m", "lucas_mateo_books_catalog"],
            input=requests + "\n",
            capture_output=True,
            text=True,
            env=env,
            timeout=30,
            check=True,
        )
        responses = [json.loads(line) for line in completed.stdout.splitlines()]
        self.assertEqual([r["id"] for r in responses], [1, 2, 3])
        payload = responses[2]["result"]["structuredContent"]
        self.assertTrue(payload["encontrado"])
        self.assertEqual(payload["libro"]["doi"], "10.5281/zenodo.24721328")


if __name__ == "__main__":
    unittest.main()
