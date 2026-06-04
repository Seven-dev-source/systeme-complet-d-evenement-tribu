from itertools import combinations
def s_c_e(famille, univers):  
    for ensemble in famille:
        if len(ensemble) == 0:
            print("Condition 1 ÉCHOUÉE : Un des ensembles est vide.")
            return False
    print("Condition 1 RÉUSSITE : Aucun ensemble n'est vide.")
    for ensemble1, ensemble2 in combinations(famille, 2):
        if len(ensemble1 & ensemble2) > 0: 
            print("Condition 2 ÉCHOUÉE : Des ensembles ont des éléments en commun.")
            return False
    print("Condition 2 RÉUSSITE : Tous les ensembles sont disjoints.")
    reunion = set()
    for ensemble in famille:
        reunion = reunion | ensemble
    if reunion != univers:
        print("Condition 3 ÉCHOUÉE : La réunion ne donne pas l'univers complet.")
        return False
    print("Condition 3 RÉUSSITE : La réunion forme bien l'univers.")
    return True



def est_tribu(tribu, univers):
    if univers not in tribu:
        print("Condition 1 ÉCHOUÉE : L'univers n'est pas dans la tribu.")
        return False
    print("Condition 1 RÉUSSITE : L'univers est bien dans la tribu.")
    for ensemble in tribu:
        complementaire = univers - ensemble
        if complementaire not in tribu:
            print("Condition 2 ÉCHOUÉE : Le complémentaire d'un ensemble n'est pas dans la tribu.")
            return False
    print("Condition 2 RÉUSSITE : Le complémentaire de chaque ensemble est dans la tribu.")
    for ensemble1, ensemble2 in combinations(tribu, 2):
        union_double = ensemble1 | ensemble2
        if union_double not in tribu:
            print("Condition 3 ÉCHOUÉE : L'union de deux ensembles n'est pas dans la tribu.")
            return False        
    print("Condition 3 RÉUSSITE : La tribu est stable par union.")
    return True


univers = {1, 2, 3, 4, 5, 6}
famille_sce = [{1, 3}, {2, 4}, {5, 6}]
tribu_test = [ set(),{1}, {2}, {1, 2}, {3, 4, 5, 6}, {1, 3, 4, 5, 6}, {2, 3, 4, 5, 6}, univers]
print(s_c_e(famille_sce, univers))
print(est_tribu(tribu_test, univers))