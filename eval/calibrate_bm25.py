"""Calibre le seuil de refus BM25 sur calibration.json puis le teste sur questions.json.

Depuis la racine du projet :
    python eval/calibrate_bm25.py

Le seuil français est choisi uniquement à partir des exemples français de
calibration, en maximisant la balanced accuracy. En cas d'égalité, le seuil
le plus élevé est retenu. Le seuil arabe reste provisoire faute d'exemples
arabes hors corpus dans le jeu de calibration.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.search.bm25 import load_articles, search_articles  # noqa: E402

CALIBRATION_PATH = ROOT / "eval" / "calibration.json"
TEST_PATH = ROOT / "eval" / "questions.json"
OUTPUT_PATH = ROOT / "eval" / "bm25_seuil_evaluation.json"
SEUIL_ARABE_PROVISOIRE = 10.0


def charger_questions(path):
    with path.open("r", encoding="utf-8") as fichier:
        questions = json.load(fichier)
    if not isinstance(questions, list):
        raise ValueError(f"{path.name} doit contenir une liste JSON.")
    return questions


def evaluer_score_top1(question, articles):
    donnees = {
        "langue": question["langue"],
        "question": question["question"],
        "query": question.get("query") or question["question"],
    }
    resultats = search_articles(donnees, articles)
    if not resultats:
        return 0.0, None
    return float(resultats[0]["bm25_score"]), str(resultats[0].get("numero"))


def matrice_confusion(lignes):
    tp = sum(l["reel_dans_corpus"] and l["accepte"] for l in lignes)
    fp = sum((not l["reel_dans_corpus"]) and l["accepte"] for l in lignes)
    tn = sum((not l["reel_dans_corpus"]) and (not l["accepte"]) for l in lignes)
    fn = sum(l["reel_dans_corpus"] and (not l["accepte"]) for l in lignes)
    return {"TP": tp, "FP": fp, "TN": tn, "FN": fn}


def balanced_accuracy(matrice):
    tp, fn = matrice["TP"], matrice["FN"]
    tn, fp = matrice["TN"], matrice["FP"]
    sensibilite = tp / (tp + fn) if tp + fn else 0.0
    specificite = tn / (tn + fp) if tn + fp else 0.0
    return (sensibilite + specificite) / 2


def construire_lignes(questions, articles):
    lignes = []
    for question in questions:
        score, article = evaluer_score_top1(question, articles)
        lignes.append({
            "id": question["id"],
            "langue": question["langue"],
            "reel_dans_corpus": question.get("niveau") != "hors",
            "score_top1": round(score, 4),
            "article_top1": article,
        })
    return lignes


def choisir_seuil_francais(lignes):
    francais = [l for l in lignes if l["langue"] == "fr"]
    positifs = sum(l["reel_dans_corpus"] for l in francais)
    negatifs = len(francais) - positifs
    if not positifs or not negatifs:
        raise ValueError(
            "La calibration française doit contenir des exemples positifs et négatifs."
        )

    candidats = sorted({l["score_top1"] for l in francais})
    evaluations = []
    for seuil in candidats:
        predictions = [
            {
                **l,
                "accepte": l["score_top1"] >= seuil,
            }
            for l in francais
        ]
        matrice = matrice_confusion(predictions)
        evaluations.append({
            "seuil": seuil,
            "balanced_accuracy": balanced_accuracy(matrice),
            "matrice_confusion": matrice,
        })

    # En cas d'égalité, on retient le seuil le plus élevé qui conserve
    # la meilleure balanced accuracy sur le jeu de calibration.
    meilleur = max(
        evaluations,
        key=lambda e: (e["balanced_accuracy"], e["seuil"]),
    )
    return round(meilleur["seuil"], 2), meilleur


def appliquer_seuils(lignes, seuil_francais, seuil_arabe):
    resultat = []
    for ligne in lignes:
        seuil = seuil_francais if ligne["langue"] == "fr" else seuil_arabe
        resultat.append({
            **ligne,
            "seuil_applique": seuil,
            "accepte": ligne["score_top1"] >= seuil,
        })
    return resultat


def main():
    articles = load_articles()
    calibration = charger_questions(CALIBRATION_PATH)
    test = charger_questions(TEST_PATH)

    lignes_calibration = construire_lignes(calibration, articles)
    seuil_francais, choix = choisir_seuil_francais(lignes_calibration)

    calibration_fr = appliquer_seuils(
        [l for l in lignes_calibration if l["langue"] == "fr"],
        seuil_francais,
        SEUIL_ARABE_PROVISOIRE,
    )
    calibration_ar = appliquer_seuils(
        [l for l in lignes_calibration if l["langue"] == "ar"],
        seuil_francais,
        SEUIL_ARABE_PROVISOIRE,
    )

    lignes_test = construire_lignes(test, articles)
    test_evalue = appliquer_seuils(
        lignes_test, seuil_francais, SEUIL_ARABE_PROVISOIRE
    )
    matrice_test = matrice_confusion(test_evalue)

    tp, fp = matrice_test["TP"], matrice_test["FP"]
    tp_fn = tp + matrice_test["FN"]
    tn_fp = matrice_test["TN"] + fp

    rapport = {
        "methode": "BM25",
        "fichiers": {
            "calibration": "eval/calibration.json",
            "test": "eval/questions.json",
        },
        "seuils": {
            "fr": seuil_francais,
            "ar": SEUIL_ARABE_PROVISOIRE,
            "note_ar": (
                "Seuil provisoire : aucun exemple arabe hors corpus "
                "n'est présent dans calibration.json."
            ),
        },
        "calibration_francaise": {
            "nombre_questions": len(calibration_fr),
            "questions_dans_corpus": sum(l["reel_dans_corpus"] for l in calibration_fr),
            "questions_hors_corpus": sum(not l["reel_dans_corpus"] for l in calibration_fr),
            "seuil_retenu": seuil_francais,
            "critere": "balanced_accuracy maximale ; seuil le plus élevé en cas d'égalité",
            "balanced_accuracy": round(choix["balanced_accuracy"], 4),
            "matrice_confusion": choix["matrice_confusion"],
            "details": calibration_fr,
        },
        "calibration_arabe": {
            "nombre_questions": len(calibration_ar),
            "questions_dans_corpus": sum(l["reel_dans_corpus"] for l in calibration_ar),
            "questions_hors_corpus": sum(not l["reel_dans_corpus"] for l in calibration_ar),
            "statut": "provisoire_non_calibrable",
            "details": calibration_ar,
        },
        "test": {
            "nombre_questions": len(test_evalue),
            "matrice_confusion": matrice_test,
            "precision_acceptation": round(tp / (tp + fp), 4) if tp + fp else None,
            "rappel_acceptation": round(tp / tp_fn, 4) if tp_fn else None,
            "taux_refus_hors_corpus": round(matrice_test["TN"] / tn_fp, 4) if tn_fp else None,
            "details": test_evalue,
        },
    }

    OUTPUT_PATH.write_text(
        json.dumps(rapport, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(f"Seuil français retenu : {seuil_francais}")
    print(f"Balanced accuracy (calibration FR) : {choix['balanced_accuracy']:.2f}")
    print(f"Seuil arabe provisoire : {SEUIL_ARABE_PROVISOIRE}")
    print("Matrice de confusion (test) :", matrice_test)
    print(f"Rapport écrit dans : {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
