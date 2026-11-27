"""Filtre lexical des textes relevant du droit du travail.

La décision est prise uniquement à partir du titre du texte.
Les exclusions explicites sont prioritaires sur les mots-clés positifs.
"""

import re
import unicodedata
from pathlib import Path
from typing import Iterable, Mapping, Any


ROOT = Path(__file__).resolve().parents[2]

# Expressions qui signalent directement un sujet lié au travail.
MOTS_CLES_TRAVAIL = (
    r"\brelations? de travail\b",
    r"\bdroit du travail\b",
    r"\btravail(?:leur|leurs|leuse|leuses|le)?\b",
    r"\bconflits? (?:collectifs?|individuels?) de travail\b",
    r"\binspection du travail\b",
    r"\bgreve\b",
    r"\bsyndical(?:e|es|aux)?\b",
    r"\bsyndicats?\b",
    r"\bsalaries?\b",
    r"\bsalaires?\b",
    r"\bremunerations?\b",
    r"\bemploi\b",
    r"\bapprentissage\b",
    r"\bformation professionnelle\b",
    r"\ballocation chomage\b",
    r"\bchomage\b",
    r"\bcontrat de travail\b",
    r"\beffectifs par emploi\b",
)

# Ces catégories sont hors du périmètre du filtre, même si un autre terme
# du titre ressemble à un mot-clé du travail.
EXCLUSIONS = (
    r"\bnomination\b",
    r"\bnommant\b",
    r"\bnomme\b",
    r"\brectificatif\b",
    r"\bavis\b",
    r"\bdecision\b",
    r"\bcommissions? administratives? paritaires?\b",
    r"\bfonctionnaires?\b",
    r"\bstatut de la magistrature\b",
    r"\bsyndic[- ]administrateur judiciaire\b",
)

_PATTERNS_TRAVAIL = tuple(re.compile(p) for p in MOTS_CLES_TRAVAIL)
_PATTERNS_EXCLUSION = tuple(re.compile(p) for p in EXCLUSIONS)


def normaliser_titre(titre: str) -> str:
    """Normalise un titre : minuscules, accents supprimés et espaces réduits."""
    if not isinstance(titre, str) or not titre.strip():
        return ""

    titre = unicodedata.normalize("NFD", titre.lower())
    titre = "".join(
        caractere
        for caractere in titre
        if unicodedata.category(caractere) != "Mn"
    )
    return re.sub(r"\s+", " ", titre).strip()


def est_droit_du_travail(titre: str) -> bool:
    """Retourne True si le titre relève du périmètre du droit du travail.

    Les exclusions (nomination, décision, avis, fonction publique, etc.)
    sont vérifiées en premier pour éviter les faux positifs.
    """
    titre_normalise = normaliser_titre(titre)
    if not titre_normalise:
        return False

    if any(pattern.search(titre_normalise) for pattern in _PATTERNS_EXCLUSION):
        return False

    return any(pattern.search(titre_normalise) for pattern in _PATTERNS_TRAVAIL)


def filtrer_textes(textes: Iterable[Mapping[str, Any]]) -> list:
    """Filtre une collection de textes (dictionnaires contenant ``titre``)."""
    return [
        texte
        for texte in textes
        if est_droit_du_travail(texte.get("titre", ""))
    ]


if __name__ == "__main__":
    import json

    echantillon = ROOT / "eval" / "filtre_echantillon.json"
    textes = json.loads(echantillon.read_text(encoding="utf-8"))
    retenus = filtrer_textes(textes)
    print(f"Textes retenus : {len(retenus)} / {len(textes)}")
    for texte in retenus:
        print(f"- {texte.get('id')}: {texte.get('titre')}")
