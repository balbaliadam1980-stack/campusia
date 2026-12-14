from datetime import date, datetime, timedelta, timezone

import pytest

from campusia.gouvernance import (Journal, Qualification, Registre, UsageNonAutorise,
                                  pseudonymiser, qualifier)

JOUR = date(2026, 11, 5)


def test_qualification_par_usage():
    assert qualifier("aide_apprentissage", True) is Qualification.TRANSPARENCE
    assert qualifier("evaluation_certificative", True) is Qualification.HAUT_RISQUE
    assert qualifier("reconnaissance_emotions", False) is Qualification.INTERDIT
    assert qualifier("redaction_interne", False) is Qualification.MINIMAL


def test_registre_autorise_la_finalite_declaree():
    cas = Registre().verifier("CU-02-qcm-entrainement", "auto_evaluation", JOUR)
    assert cas.qualification is Qualification.TRANSPARENCE


def test_usage_certificatif_du_qcm_refuse():
    with pytest.raises(UsageNonAutorise, match="ouvrir une nouvelle fiche"):
        Registre().verifier("CU-02-qcm-entrainement", "evaluation_certificative", JOUR)


def test_fiche_echue_refusee():
    with pytest.raises(UsageNonAutorise, match="réexamen dépassée"):
        Registre().verifier("CU-01-tuteur", "aide_apprentissage", date(2027, 7, 1))


def test_haut_risque_sans_controle_humain_signale():
    reg = Registre()
    cas = reg.cas["CU-02-qcm-entrainement"]
    cas.finalite, cas.qualification = "evaluation_certificative", Qualification.HAUT_RISQUE
    assert "haut risque sans contrôle humain désigné" in cas.anomalies(JOUR)


def test_journal_pseudonymise_et_purge():
    j = Journal(secret=b"cle-dpo", conservation_jours=90)
    maintenant = datetime(2026, 11, 5, tzinfo=timezone.utc)
    e = j.consigner("etu-42", "CU-01-tuteur", "claude-sonnet-5-5", ["reseaux#2"], quand=maintenant)
    assert e.pseudonyme == pseudonymiser("etu-42", b"cle-dpo") and "etu-42" not in e.pseudonyme
    j.consigner("etu-7", "CU-01-tuteur", "gpt-6.2-sol", [], quand=maintenant - timedelta(days=120))
    assert j.purger(maintenant) == 1 and len(j.entrees) == 1


def test_generation_certificative_bloquee_avant_appel_au_modele():
    from campusia.quiz import generate_quiz

    class RouteurInterdit:
        def chat(self, *_):
            raise AssertionError("le modèle ne doit pas être appelé")

    with pytest.raises(UsageNonAutorise):
        generate_quiz(RouteurInterdit(), None, "SQL", finalite="evaluation_certificative")
