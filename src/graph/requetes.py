"""
Requêtes métier sur le graphe de connaissances Jurideazor.

Le script lit l'export JSON produit par build_graph.py :
    data/graph/graphe.json

Usage depuis la racine du projet :
    python src/graph/requetes.py
    python src/graph/requetes.py --question q1
    python src/graph/requetes.py --question q2
    python src/graph/requetes.py --question q3
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
GRAPH_PATH = ROOT / "data" / "graph" / "graphe.json"


def load_graph(path: Path = GRAPH_PATH) -> tuple[dict[str, dict[str, Any]], list[dict[str, Any]]]:
    """Charge l'export JSON et indexe les noeuds par identifiant."""
    with path.open("r", encoding="utf-8") as file:
        graph = json.load(file)

    nodes = {
        node["id"]: node
        for node in graph.get("noeuds", [])
        if isinstance(node, dict) and node.get("id")
    }
    relations = graph.get("relations", [])
    return nodes, relations


def query_articles_abroges(
    nodes: dict[str, dict[str, Any]],
    relations: list[dict[str, Any]],
    texte_abrogeant: str = "ord:97-03",
) -> list[dict[str, Any]]:
    """Retourne les articles auxquels le texte indiqué applique une relation abroge."""
    results = []
    for relation in relations:
        if (
            relation.get("relation") == "abroge"
                       and (
                relation.get("source") == texte_abrogeant
                or str(relation.get("source", "")).startswith(texte_abrogeant + "/art:")
            )
        ):
            article = nodes.get(relation.get("cible"))
            if article and article.get("classe") == "Article":
                results.append({
                    "article_id": article["id"],
                    "numero": article.get("numero", ""),
                    "texte": article.get("texte", ""),
                    "date_abrogation": relation.get("date", ""),
                    "jo": relation.get("jo", ""),
                })
    return sorted(results, key=lambda item: _article_number_key(item["numero"]))


def query_textes_modifiant_article(
    nodes: dict[str, dict[str, Any]],
    relations: list[dict[str, Any]],
    article_id: str = "loi:90-11/art:12",
) -> list[dict[str, Any]]:
    """Retourne les textes dont un article ou le texte lui-même modifie l'article ciblé."""
    results = []
    for relation in relations:
        if relation.get("relation") != "modifie" or relation.get("cible") != article_id:
            continue

        source_id = relation.get("source", "")
        source_node = nodes.get(source_id, {})
        # Une relation peut partir d'un article du texte modificatif.
        texte_id = source_node.get("texte") if source_node.get("classe") == "Article" else source_id
        texte_node = nodes.get(texte_id, {})

        results.append({
            "texte_id": texte_id,
            "texte_titre": texte_node.get("titre", ""),
            "article_modificateur": source_id if source_node.get("classe") == "Article" else "",
            "date": relation.get("date", ""),
            "jo": relation.get("jo", ""),
        })

    # Une ligne par relation ; l'identifiant du texte permet d'identifier le texte modificatif.
    return sorted(results, key=lambda item: (item["date"], item["texte_id"], item["article_modificateur"]))


def query_articles_en_vigueur_chapitre(
    nodes: dict[str, dict[str, Any]],
    chapitre: str = "Chapitre III - Durée du travail",
    texte_id: str = "loi:90-11",
) -> list[dict[str, Any]]:
    """Retourne les articles en vigueur appartenant au chapitre demandé."""
    results = []
    for node in nodes.values():
        if (
            node.get("classe") == "Article"
            and node.get("texte") == texte_id
            and node.get("chapitre") == chapitre
            and node.get("statut") == "en vigueur"
        ):
            results.append({
                "article_id": node["id"],
                "numero": node.get("numero", ""),
                "titre": node.get("titre", ""),
                "statut": node.get("statut", ""),
            })
    return sorted(results, key=lambda item: _article_number_key(item["numero"]))


def _article_number_key(value: str) -> tuple[int, str]:
    """Tri numérique des numéros d'articles, avec suffixe éventuel."""
    digits = "".join(char for char in str(value) if char.isdigit())
    return (int(digits) if digits else 0, str(value))


def print_q1(nodes: dict[str, dict[str, Any]], relations: list[dict[str, Any]]) -> None:
    results = query_articles_abroges(nodes, relations)
    print("\nQ1 — Articles abrogés par l'ordonnance 97-03")
    if not results:
        print("Aucun article trouvé dans l'export.")
        return
    for item in results:
        print(f"- Article {item['numero']} ({item['article_id']})")
    print(f"Total : {len(results)} article(s)")


def print_q2(nodes: dict[str, dict[str, Any]], relations: list[dict[str, Any]]) -> None:
    results = query_textes_modifiant_article(nodes, relations)
    print("\nQ2 — Textes ayant modifié l'article 12 de la loi 90-11")
    if not results:
        print("Aucun texte trouvé dans l'export.")
        return
    for item in results:
        title = item["texte_titre"] or item["texte_id"]
        detail = f" (article source : {item['article_modificateur']})" if item["article_modificateur"] else ""
        print(f"- {title} [{item['texte_id']}]{detail} — date : {item['date']} — {item['jo']}")
    print(f"Total : {len(results)} relation(s) de modification")


def print_q3(nodes: dict[str, dict[str, Any]]) -> None:
    results = query_articles_en_vigueur_chapitre(nodes)
    print("\nQ3 — Articles en vigueur du chapitre « Durée du travail »")
    if not results:
        print("Aucun article trouvé dans l'export.")
        return
    for item in results:
        print(f"- Article {item['numero']} ({item['article_id']}) — {item['statut']}")
    print(f"Total : {len(results)} article(s)")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Exécuter les trois requêtes de compétence sur le graphe Jurideazor."
    )
    parser.add_argument(
        "--question",
        choices=("q1", "q2", "q3", "all"),
        default="all",
        help="Question à exécuter (par défaut : all).",
    )
    parser.add_argument(
        "--graph",
        type=Path,
        default=GRAPH_PATH,
        help="Chemin vers graphe.json (par défaut : data/graph/graphe.json).",
    )
    args = parser.parse_args()

    if not args.graph.is_file():
        parser.error(
            f"Export introuvable : {args.graph}. "
            "Exécuter d'abord python src/graph/build_graph.py."
        )

    nodes, relations = load_graph(args.graph)
    print(f"Graphe chargé : {len(nodes)} nœuds, {len(relations)} relations.")

    if args.question in ("q1", "all"):
        print_q1(nodes, relations)
    if args.question in ("q2", "all"):
        print_q2(nodes, relations)
    if args.question in ("q3", "all"):
        print_q3(nodes)


if __name__ == "__main__":
    main()
