"""Generate a grounded, cited answer for Karim using the reasoning chain."""

import argparse
import hashlib
import json
import os
import re
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from src.reasoning.chaines import chaine_karim


ROOT = Path(__file__).resolve().parents[2]
CACHE_DIR = ROOT / "data" / "cache"
DEFAULT_OUTPUT = ROOT / "docs" / "reponse_karim.md"
ECARTS_FILE = ROOT / "docs" / "ecarts_ar_fr.md"
PROMPT_VERSION = "karim-v5"


def collect_article_numbers(data):
    """Collect article numbers referenced in the reasoning chain."""
    numbers = set()

    def walk(value):
        if isinstance(value, dict):
            for item in value.values():
                walk(item)
        elif isinstance(value, list):
            for item in value:
                walk(item)
        elif isinstance(value, str):
            for match in re.findall(
                r"art(?:icle)?\s*[:.]?\s*(\d+)",
                value,
                flags=re.IGNORECASE,
            ):
                numbers.add(int(match))

    walk(data)
    return numbers


def find_relevant_discrepancies(article_numbers):
    """Return only discrepancy lines relevant to cited articles."""
    if not ECARTS_FILE.exists():
        return "Fichier docs/ecarts_ar_fr.md absent."

    content = ECARTS_FILE.read_text(encoding="utf-8")
    relevant_lines = []

    for line in content.splitlines():
        # Markdown table rows: | 18 | ...
        table_match = re.match(r"^\s*\|\s*(\d+)\s*\|", line)

        # Text references: Art. 18, article 18, etc.
        text_matches = re.findall(
            r"art(?:icle)?\.?\s*(\d+)",
            line,
            flags=re.IGNORECASE,
        )

        line_numbers = set()
        if table_match:
            line_numbers.add(int(table_match.group(1)))
        line_numbers.update(int(n) for n in text_matches)

        if line_numbers.intersection(article_numbers):
            relevant_lines.append(line)

    if not relevant_lines:
        return (
            "Aucun écart AR/FR du fichier ecarts_ar_fr.md "
            "ne concerne les articles cités dans cette analyse."
        )

    return "\n".join(relevant_lines)


def build_prompt(chain, discrepancy_context):
    evidence = json.dumps(chain, ensure_ascii=False, indent=2)

    return f"""
Tu es un assistant qui explique le droit du travail algérien.
Tu dois répondre au cas Karim uniquement à partir des éléments du corpus
fournis ci-dessous.

RÈGLES OBLIGATOIRES :
- N'invente aucune règle, date, version, durée ou conséquence juridique.
- Distingue les faits déclarés des faits juridiquement établis.
- Cite chaque article avec son numéro, son texte source, son JO et sa
  période de validité lorsqu'ils sont disponibles.
- Si une date de validité est absente, dis explicitement qu'elle est absente.
- Ne présente pas une version non relue comme une version vérifiée.
- Pour l'article 14, explique que les métadonnées ne permettent pas
  d'établir avec certitude sa période de validité.
- Ne conclus pas automatiquement que le CDD est requalifié en CDI :
  présente l'article 14 comme disposition candidate et expose la limite
  des preuves disponibles.
- Pour l'article 73-5, indique que la durée minimale du délai-congé dépend
  des accords ou conventions collectives absents du corpus.
  Ne donne aucun nombre de jours ou de mois.
- Ne présume pas que la rupture est disciplinaire.
- Le fait fourni indique seulement qu'aucun préavis n'a été déclaré.
  Écris "aucun préavis n'a été déclaré" et n'ajoute pas le mot "écrit".
- Présente l'article 73-5 comme une règle conditionnelle.
  N'affirme pas que Karim bénéficie automatiquement du délai-congé
  tant que les conditions d'application ne sont pas établies.
- Présente les informations du dossier comme des faits rapportés ou déclarés,
  et non comme des faits indépendamment prouvés.
- Pour l'article 14, précise que la version arabe édition 1990 est relue
  (relu=true), tandis que la version française édition 1997 n'est pas relue
  (relu=false).
- Ne prétends pas que les versions arabe et française de l'article 14
  sont identiques ou équivalentes sans comparaison vérifiée.
- Pour la version arabe de l'article 14, mentionne que la source indique
  JO n° 17/1990, édition arabe (OCR), même si le champ JO est vide.
- Pour l'article 12, explique que l'ordonnance 96-21 ajoute un cinquième cas :
  les activités ou emplois à durée limitée ou temporaires par nature.
  Ne présente pas le texte modifié comme strictement identique au texte initial.
- Le contenu consolidé de l'article 12 après modification par l'ordonnance
  96-21 est disponible dans la chaîne ; ne prétends pas que seul un résumé
  ou une simple mention de ce contenu est fourni.
- Distingue le contenu consolidé de l'article 12 du texte autonome
  de l'ordonnance 96-21, qui n'est pas fourni séparément.
- Pour l'article 73-5, distingue la condition relative à l'absence
  de faute grave de la question de la durée minimale fixée par les
  accords ou conventions collectives.
- Ne déduis pas que les accords collectifs n'existent pas simplement
  parce qu'ils sont absents du corpus ; indique seulement que leur
  contenu n'est pas disponible pour déterminer la durée.
- Les renouvellements sont déclarés comme "plusieurs, sans interruption" ;
  leur nombre exact n'est pas connu.
- Ne qualifie pas les versions de l'article 14 d'écart AR/FR officiel
  sauf si cet écart est explicitement documenté dans le fichier fourni.
- Ne présente pas les articles 73-2 à 73-4 comme automatiquement applicables
  au cas Karim.
- Ne calcule pas d'indemnité et ne promets pas un résultat judiciaire.
- Si le corpus ne permet pas de répondre à une question précise, écris :
  "Je ne trouve pas de règle suffisante dans le corpus pour conclure."
- Si un écart AR/FR pertinent est fourni, signale-le explicitement
  sans choisir arbitrairement une version.
- Réponds en français clair et accessible.

RÈGLES DE PRÉCISION V5 :

- Article 73-5 :
  Distingue la condition relative à l'absence de faute grave
  de la fixation de la durée minimale par les accords ou conventions
  collectives. Ne présente pas l'existence d'un accord collectif
  comme une condition juridique supplémentaire.
  Si leur contenu est absent du corpus, indique seulement que la durée
  ne peut pas être déterminée à partir du corpus.

- Article 14 :
  Présente séparément les deux éditions.
  La version arabe édition 1990 est relue (relu=true).
  La version française édition 1997 n'est pas relue (relu=false).
  Attribue le contenu juridique à la version concernée et précise
  la limite de vérification de la version française.
  Ne confirme aucune identité ou équivalence entre les deux textes.

- Article 12 :
  Le contenu consolidé de l'article 12 après la modification de 1996
  est disponible dans la chaîne de raisonnement.
  Distingue ce contenu consolidé du texte autonome de l'ordonnance 96-21,
  qui n'est pas fourni séparément.
  Ne dis jamais que le contenu consolidé est disponible uniquement
  dans des versions de l'ordonnance.

FORMAT OBLIGATOIRE :

a) Réponse courte
Donne une réponse synthétique, en séparant ce qui est établi de ce qui
reste incertain.

b) Explication simple
Explique les faits, les règles candidates et leur application prudente
au cas Karim.

c) Articles cités et versions
Pour chaque article cité, indique :
- numéro de l'article ;
- texte source et numéro du JO si disponibles ;
- langue/édition ;
- dates de validité si disponibles ;
- contenu utile, résumé fidèlement ;
- limites de vérification éventuelles.

d) Niveau de confiance et limites
Explique ce que le corpus permet d'affirmer et ce qu'il ne permet pas
de trancher.

CONTEXTE DES ÉCARTS AR/FR :
{discrepancy_context}

DONNÉES STRUCTURÉES DE LA CHAÎNE KARIM :
{evidence}
""".strip()


def generate_answer(model, prompt, force=False):
    """Use cache when possible; otherwise make exactly one LLM call."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    cache_key = hashlib.sha256(
        f"{PROMPT_VERSION}\n{model}\n{prompt}".encode("utf-8")
    ).hexdigest()

    cache_file = CACHE_DIR / f"karim_{cache_key}.json"

    if cache_file.exists() and not force:
        cached = json.loads(cache_file.read_text(encoding="utf-8"))
        return cached["answer"], 0, True, cache_file

    load_dotenv(ROOT / ".env")
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY introuvable. Vérifie le fichier .env "
            "à la racine du projet."
        )

    from groq import Groq

    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": (
                    "Tu es un assistant juridique prudent. "
                    "Tu respectes strictement les preuves fournies "
                    "et tu n'inventes jamais de règle."
                ),
            },
            {"role": "user", "content": prompt},
        ],
        temperature=0,
    )

    answer = response.choices[0].message.content

    if not answer or not answer.strip():
        raise RuntimeError("Le modèle a retourné une réponse vide.")

    cache_data = {
        "model": model,
        "prompt_version": PROMPT_VERSION,
        "answer": answer,
        "created_at": datetime.now().astimezone().isoformat(),
        "llm_calls_to_generate": 1,
    }

    cache_file.write_text(
        json.dumps(cache_data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    return answer.strip(), 1, False, cache_file


def write_report(output, model, chain, answer, calls, cache_hit):
    output.parent.mkdir(parents=True, exist_ok=True)

    facts = json.dumps(
        chain["faits_extraits"],
        ensure_ascii=False,
        indent=2,
    )

    report = f"""# Réponse RAG – Cas Karim

- **Modèle :** {model}
- **Date de génération :** {datetime.now().astimezone():%Y-%m-%d %H:%M %Z}
- **Source du raisonnement :** `chaine_karim()`
- **Appels LLM durant cette exécution :** {calls}
- **Cache utilisé :** {"Oui" if cache_hit else "Non"}

## Faits extraits

```json
{facts}
```

## Réponse

{answer}

## Conclusion issue de la chaîne de raisonnement

{chain["conclusion"]}
"""

    output.write_text(report, encoding="utf-8")
    print(f"Rapport enregistré : {output}")
    print(f"Appels LLM durant cette exécution : {calls}")
    print(f"Cache utilisé : {'Oui' if cache_hit else 'Non'}")


def main():
    parser = argparse.ArgumentParser(
        description="Générer une réponse RAG pour le cas Karim."
    )
    parser.add_argument(
        "--model",
        default="openai/gpt-oss-120b",
    )
    parser.add_argument(
        "--out",
        default=str(DEFAULT_OUTPUT),
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Ignorer le cache et appeler le modèle.",
    )
    args = parser.parse_args()

    chain = chaine_karim()

    article_numbers = collect_article_numbers(chain)
    discrepancies = find_relevant_discrepancies(article_numbers)

    prompt = build_prompt(chain, discrepancies)

    answer, calls, cache_hit, _ = generate_answer(
        args.model,
        prompt,
        force=args.force,
    )

    write_report(
        Path(args.out),
        args.model,
        chain,
        answer,
        calls,
        cache_hit,
    )


if __name__ == "__main__":
    main()
