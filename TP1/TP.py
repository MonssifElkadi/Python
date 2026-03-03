def verifier_enregistrement(nom, matiere, note, grp):
    if nom == "":
        return False, "nom vide"
    if matiere == "":
        return False, "matiere vide"
    if grp == "":
        return False, "groupe vide"
    try:
        note_num = float(note)
    except (TypeError, ValueError):
        return False, "note non numerique"
    if note_num < 0 or note_num > 20:
        return False, "note hors intervalle"
    return True, ""


def valider(data):
    Valid = []
    i = 0
    for nom, matiere, note, grp in data:
        i += 1
        ok, raison = verifier_enregistrement(nom, matiere, note, grp)
        if not ok:
            print(False, f"dans la ligne {i} {raison}")
        else:
            Valid.append((nom, matiere, float(note), grp))
    return Valid
def errone(data):
    Errone = []
    i=0
    for nom,matiere, note, grp in data:
        i+=1
        ok, raison = verifier_enregistrement(nom, matiere, note, grp)
        if not ok:
            Errone.append({
                "ligne": i,
                "enregistrement": (nom, matiere, note, grp),
                "raison": raison
            })
    return Errone

def matier(data):
    matieres = []
    for nom,matiere,note,grp in data:
        matieres.append(matiere)
    matieres_uni = set(matieres)
    return matieres_uni

def doublons(data):
    vus = set()
    doublons_exact = set()
    for enr in data:
        if enr in vus:
            doublons_exact.add(enr)
        else:
            vus.add(enr)
    return doublons_exact


def struct_etudiant(valides):
    etudiants = {}
    for nom, matiere, note, grp in valides:
        if nom not in etudiants:
            etudiants[nom] = {}
        if matiere not in etudiants[nom]:
            etudiants[nom][matiere] = []
        etudiants[nom][matiere].append(note)
    return etudiants


def struct_groupe(valides):
    groupes = {}
    for nom, matiere, note, grp in valides:
        if grp not in groupes:
            groupes[grp] = set()
        groupes[grp].add(nom)
    return groupes


def somme_rec(valeurs):
    if valeurs == []:
        return 0
    return valeurs[0] + somme_rec(valeurs[1:])


def moyenne(valeurs):
    if valeurs == []:
        return 0
    return somme_rec(valeurs) / len(valeurs)


def moyennes_etudiants(etudiants):
    resultat = {}
    for nom in etudiants:
        notes_toutes = []
        moy_par_matiere = {}
        for matiere in etudiants[nom]:
            notes = etudiants[nom][matiere]
            for n in notes:
                notes_toutes.append(n)
            moy_par_matiere[matiere] = moyenne(notes)
        resultat[nom] = {
            "generale": moyenne(notes_toutes),
            "par_matiere": moy_par_matiere
        }
    return resultat


def alertes_anomalies(etudiants, valides, matieres, seuil_groupe=10, seuil_ecart=10):
    alertes = {
        "multi_notes_matiere": [],
        "profil_incomplet": [],
        "groupes_faibles": [],
        "ecarts_importants": []
    }

    for nom in etudiants:
        for matiere in etudiants[nom]:
            if len(etudiants[nom][matiere]) > 1:
                alertes["multi_notes_matiere"].append({
                    "nom": nom,
                    "matiere": matiere,
                    "notes": etudiants[nom][matiere]
                })

    for nom in etudiants:
        manquantes = []
        for m in matieres:
            if m not in etudiants[nom]:
                manquantes.append(m)
        if manquantes:
            alertes["profil_incomplet"].append({
                "nom": nom,
                "manquantes": manquantes
            })

    notes_groupes = {}
    for nom, matiere, note, grp in valides:
        if grp not in notes_groupes:
            notes_groupes[grp] = []
        notes_groupes[grp].append(note)
    for grp in notes_groupes:
        if moyenne(notes_groupes[grp]) < seuil_groupe:
            alertes["groupes_faibles"].append({
                "groupe": grp,
                "moyenne": moyenne(notes_groupes[grp])
            })

    for nom in etudiants:
        toutes = []
        for matiere in etudiants[nom]:
            for n in etudiants[nom][matiere]:
                toutes.append(n)
        if toutes:
            ecart = max(toutes) - min(toutes)
            if ecart >= seuil_ecart:
                alertes["ecarts_importants"].append({
                    "nom": nom,
                    "ecart": ecart
                })

    return alertes



donnees = [
 ("Sara", "Math", 12, "G1"),
 ("Sara", "Info", 14, "G1"),
 ("Ahmed", "Math", 9, "G2"),
 ("Adam", "Chimie", 18, "G1"),
 ("Sara", "Math", 11, "G1"),
 ("Bouchra", "Info", "abc", "G2"),
 ("", "Math", 10, "G1"),
 ("Yassine", "Info", 22, "G2"),
 ("Ahmed", "Info", 13, "G2"),
 ("Adam", "Math", None, "G1"),
 ("Sara", "Chimie", 16, "G1"),
 ("Adam", "Info", 7, "G1"),
 ("Ahmed", "Math", 9, "G2"),
 ("Hana", "Physique", 15, "G3"),
 ("Hana", "Math", 8, "G3"),
]
Valider = valider(donnees)
Erronne= errone(donnees)
print(Valider)
print("pour les erronee--")
print(Erronne)
matieres = matier(Valider)
print("les matieres dispo ------")
print(matieres)

doublons_exact = doublons(donnees)
print("doublons exact ----")
print(doublons_exact)

etudiants = struct_etudiant(Valider)
print("etudiants ----")
print(etudiants)

groupes = struct_groupe(Valider)
print("groupes ----")
print(groupes)

moyennes = moyennes_etudiants(etudiants)
print("moyennes ----")
print(moyennes)

alertes = alertes_anomalies(etudiants, Valider, matieres)
print("alertes ----")
print(alertes)