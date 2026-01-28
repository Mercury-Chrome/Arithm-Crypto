from sympy import *
import sympy

# Fonction pour l'exponentiation modulaire (méthode de l'exponentiation rapide)
def mod_exp(base, exp, mod):
    result = 1
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exp //= 2
    return result



# Utilisation de l'algorithme d'Euclide étendu pour trouver l'inverse de alpha modulo φ(N)
def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0

    g, x1, y1 = extended_gcd(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return g, x, y



# Algorithme d'Euclide pour calculer le nombre d'étapes nécessaires pour calculer le PGCD
def euclidean_steps(a, b):
    steps = 0
    while b != 0:
        a, b = b, a % b
        steps += 1
    return steps



def printList(L):
	for elt in L:
		print(elt, end = ' ')
	print()



# Baby-step giant-step pour calculer le logarithme discret
def baby_giant_log(p, g, b):
    m = int(p**0.5) + 1  # Choisir m ≈ √p
    baby_steps = {}

    # Étape 1: Baby-steps - Calculer g^i mod p pour i = 0, 1, ..., m-1
    for i in range(m):
        baby_steps[mod_exp(g, i, p)] = i

    # Étape 2: Calculer l'inverse de g^m mod p (c'est-à-dire g^(-m) mod p)
    g_m_inv = mod_inverse(mod_exp(g, m, p), p)

    # Étape 3: Giant-steps - Calculer b * (g^(-m))^j mod p et chercher une correspondance avec les baby_steps
    current = b
    for j in range(m):
        if current in baby_steps:
            return j * m + baby_steps[current]
        current = (current * g_m_inv) % p  # multiplier par g^(-m) pour chaque étape

    return None  # Aucun logarithme trouvé



def euclide(a, b):
    steps = 0
    while b != 0:
        a, b = b, a % b
        steps += 1
    return steps



def trouver_a(x1, x2, p, etape):
    for a in range(x1, x2):
        if euclide(a, p) - 1 == etape:
            print(a)



def discrete_logarithm(p, g, b, m):
    # Générer la table des m premières puissances de g modulo p (baby steps)
    baby_steps = [pow(g, i, p) for i in range(m)]
    baby_steps_indices = {val: idx for idx, val in enumerate(baby_steps)}

    # Trouver l'inverse de g^m modulo p (cela correspond à 7^(-9) dans l'exemple)
    inverse_g_m = pow(g, -m, p)
    
    # Calcul du plus petit i tel que b * g^(-m * i) soit dans la table
    found = False
    i = 0
    while not found and i < m:
        result = (b * pow(inverse_g_m, i, p)) % p
        if result in baby_steps_indices:
            found = True
        else:
            i += 1

    # Si une solution a été trouvée, calculer log_g(b)
    if found:
        log_g_b = i * m + baby_steps_indices[result]
        multiplications = i  # Nombre de multiplications effectuées
        return i, log_g_b, multiplications
    else:
        return None, None, None



def generate_exponentiation_lists(base, r):
    """
    Génère les listes S et A pour l'élévation à la puissance en utilisant l'algorithme binaire.

    :param base: La base a (l'entier à élever à la puissance N)
    :param r: Liste des bits représentant l'exposant en binaire (droite à gauche)
    :return: (n_binary, n_decimal, S, A) où S et A sont les listes d'exposants calculés
    """
    # Construire N en binaire et en décimal
    n_binary = ''.join(['1' if bit == 1 else '0' if bit == 0 else '' for bit in r])
    n_decimal = int(n_binary, 2)

    # Initialiser les listes
    S = []  # Puissances intermédiaires utilisées pour élever à la puissance N
    A = []  # Exposants correspondants
    current_exp = 0  # Exposant actuel
    current_value = 1  # Valeur initiale de base^current_exp

    # Parcourir les bits de r de droite à gauche
    for i, bit in enumerate(r):
        if bit is not None:  # Ignorer les valeurs manquantes
            if i == 0:
                current_exp = 1  # Premier bit donne a^1
            else:
                current_exp = 2 * current_exp + (1 if bit == 1 else 0)

            S.append(current_exp - (1 if bit == 1 else 0))  # Stocker la puissance S (pour base^(2^i))
            A.append(current_exp)  # Stocker la puissance exacte pour A (base^N)

    # Retourner les résultats
    return n_binary, n_decimal, S, A



def calcule_r(S, A):
	r = []
	for i in range(len(S)):
		if (S[i] == A[i]):
			r.append(0)
		else:
			r.append(1)
	return r



def calculer_cle(N):
    return (-N % 73)



def check_validity(letter, number):
    letter_value = ord(letter) - ord('A') - 1
    full_number = str(letter_value) + str(number)
    return int(full_number) % 9 == 8



def rang_alphabet(lettre):
    return ord(lettre) - ord('A') + 1



def est_billet_valide(billet, lettre):
    ## Remplacer la lettre par son rang dans l'alphabet (A=1, B=2, ..., Z=26)
    rang = ord(lettre) - ord('A') + 1
    # Créer le numéro complet en remplaçant la lettre par son rang
    numero_complet = str(rang) + str(billet)

    # Vérifier si le reste de la division par 9 est 8
    return int(numero_complet) % 9 == 8



def calculer_cle(N, modulo):
    """
    Calcule la clé d'authentification pour un entier N.
    """
    return (-(N % modulo)) % modulo



def trouver_corrections_etendues(N, C_attendu, decalage):
    """
    Trouve toutes les corrections possibles pour un entier N,
    en testant tous les décalages possibles (-9 à +9) sur chaque chiffre.
    """
    corrections = set()
    N_str = str(N)
    modulo = 73
    mod_base = (-C_attendu) % modulo  # Valeur cible pour N_corr mod 73

    # Parcourir chaque chiffre de N
    for i in range(len(N_str)):
        chiffre_original = int(N_str[i])

        chiffre_corrige = chiffre_original + decalage
        
        # Vérifier si le chiffre corrigé est valide
        if 0 <= chiffre_corrige <= 9:
            # Construire le nouveau N_corr
            N_corr = int(N_str[:i] + str(chiffre_corrige) + N_str[i+1:])
            
            # Vérifier si N_corr mod 73 donne le bon résultat
            if N_corr % modulo == mod_base:
                corrections.add(N_corr)
    
    return corrections





###//------ Cryptage RSA ------\\###
"""
# Définition des valeurs
N = 327581849284782400193
alpha = 46797407041339815271
M = 104726949714037415830


# Calcul du message chiffré
C = mod_exp(M, alpha, N)
print(C)
"""
##-------- Cryptage RSA --------###





###//------ Cryptanalyse RSA ------\\###
"""
# Définition des valeurs
N = 52114787295790016026504542797
alpha = 17371595765263338675507853711
# Définition du message chiffré
C = 30381403748753095347890682500


# Trouver la factorisation de N
factors = sympy.factorint(N)

# Calcul de φ(N) = (p-1)*(q-1) si N = p * q
p, q = list(factors.keys())
phi_N = (p - 1) * (q - 1)

# Trouver l'inverse de alpha modulo φ(N)
g, beta, _ = extended_gcd(alpha, phi_N)

# Si g = 1, alors beta est l'inverse
beta = beta % phi_N
print( beta )

# Déchiffrement du message
M = mod_exp(C, beta, N)
print(M)
"""
###-------- Cryptanalyse RSA --------###





###//------ Système de Diffie-Hellman ------\\###
"""
# Définition des données
p = 4923253
g = 2
g_n_mod_p = 2075638
m = 3404167


# Calcul de g^m mod p (votre clé publique)
g_m_mod_p = mod_exp(g, m, p)

# Calcul du secret commun (g^n)^m mod p, qui est équivalent à (g^m)^n mod p
secret_common = mod_exp(g_n_mod_p, m, p)
print( secret_common )
"""
###-------- Système de Diffie-Hellman --------###





###//------ Autour de l'algorithme d'Euclide I ------\\###
"""
# Définition des données
x1 = 93
x2 = 126
p = 93
etape = 5


trouver_a(x1, x2, p, etape)
"""
###-------- Autour de l'algorithme d'Euclide I --------###





###//------ Elévation à la puissance ------\\###
"""
# Définition des données
S1 = [2, 6, 14, 28, 56]
A1 = [3, 7, 14, 28, 56]
rg = [1]
rd = [1, 1, 1, 1, 0, 1]


# N en binaire
r = rg + calcule_r(S1, A1) + rd

n_binary, n_decimal, S, A = generate_exponentiation_lists(2, r)

# Affichage des résultats
print(f"N en binaire : {n_binary}")
print(f"N en décimal : {n_decimal}")
print("Liste S = ", end=''), printList(S[len(S1) + 1:])
print("Liste A = ", end=''), printList(A[len(A1) + 1:])
"""
###-------- Elévation à la puissance --------###





###//------ Logarithme discret, baby-giant I ------\\###
"""
# Définition des données
p = 71
g = 7
m = 9
inverse = 68
b = 9


# Table des m premières puissances de 2 dans (ℤ/131ℤ)*
# La première ligne correspond à l'exposant, la deuxième à la valeur 2^exposant mod 131
baby_steps = [(i, pow(g, i, p)) for i in range(m)]

# Table des puissances de 2^(-12) modulo 131
giant_steps = [(i, pow(2, -m, p)) for i in range(m)]

# Le nombre d'éléments de (ℤ/131ℤ)* stockés dans la table
elements_stored = len(baby_steps) + 1

print( elements_stored )


i, log_g_b, multiplications = discrete_logarithm(p, g, b, m)

print(i)
print(log_g_b)
print(multiplications)
"""
###-------- Logarithme discret, baby-giant I --------###





###//------ Logarithme discret, pas de bébé-géant II ------\\###
"""
# Définition des données
p = 127
g = 3
m = 12

b = 14

# Construire le vecteur dont la i-ième composante est 6^(i-1) mod 109 pour 1 ≤ i ≤ 11
vector = [pow(g, i-1, p) for i in range(1, m+1)]

printList(vector)

# Table des puissances de 6 dans (ℤ/109ℤ)* (exposants de 0 à 10)
exponents = list(range(m))
values = [pow(g, exp, p) for exp in exponents]

# Trier la table par les valeurs et réorganiser les exposants en conséquence
sorted_values_with_exponents = sorted(zip(values, exponents))

# Extraire la table triée : la première ligne est les exposants, la deuxième ligne est les valeurs
sorted_exponents = [x[1] for x in sorted_values_with_exponents]
sorted_values = [x[0] for x in sorted_values_with_exponents]

printList(sorted_exponents)
printList(sorted_values)

# Calcul de l'inverse de 5 modulo 193
inverse_g = pow(g, -1, p)

# Calcul de 5^(-14) modulo 193
inverse_g_m = pow(g, -m, p)

# Nombre d'éléments de (ℤ/193ℤ)* stockés dans la table (table des m premières puissances)
elements_stored = 2 * m

# Affichage des résultats
print(f"5^(-1) ≡ {inverse_g} [{p}]")
print(f"5^(-{m}) ≡ {inverse_g_m} [{p}]")
print(f"Nombre d'éléments stockés : {len(sorted_exponents) + 2}")

i, log_g_b, multiplications = discrete_logarithm(p, g, b, m)

# Affichage des résultats
print(f"Le plus petit entier i : {i}")
print(f"log_{g}({b}) = {log_g_b}")
print(f"Nombre de multiplications : {multiplications}")
"""
###-------- Logarithme discret, pas de bébé-géant II --------###





###//------ Billets de banque I ------\\###
"""
# Définition des données
numero = "P01260755932"


# Remplacer la lettre par son rang dans l'alphabet
lettre = numero[0]
serie = numero[1:]

if ord('A') <= ord(lettre) <= ord('Z'):
	rang_let = rang_alphabet(lettre)	# Calcul du rang de la lettre dans l'alphabet
	# Numéro du billet
	numero_billet = str(rang_let) + serie	# Former le nombre avec la lettre remplacée
else:
	numero_billet = numero	# Former le nombre avec la lettre remplacée

# Convertir en entier
numero_billet_int = int(numero_billet)

# Calculer le reste de la division par 9
reste = numero_billet_int % 9

# Vérifier si le reste est 8
billet_status = "peut-être vrai" if reste == 8 else "faux"

# Afficher le résultat
print(f"Le reste de la division de {numero_billet_int} par 9 est {reste}")
print(f"Le billet est {billet_status}.")
"""
###-------- Billets de banque I --------###





###//------ Billets de banque II ------\\###	// A terminer
"""
# Définition des donnée
billet = 77514003426

pays_dict = {
    'Allemagne': 'X',
    'Autriche': 'N',
    'Belgique': 'Z',
    'Chypre': 'G',
    'Espagne': 'V',
    'Finlande': 'L',
    'France': 'U',
    'Grèce': 'Y',
    'Irlande': 'T',
    'Italie': 'S',
    'Malte': 'F',
    'Pays-Bas': 'P',
    'Portugal': 'M',
    'Slovaquie': 'E',
    'Slovénie': 'H',
}

# Vérifier pour chaque pays
# Liste des pays valides
pays_valides = []

# Vérification pour chaque pays
for pays, lettre in pays_dict.items():
    if est_billet_valide(billet, lettre):
        pays_valides.append(pays)

# Affichage des pays valides
print("Les pays possibles pour ce billet sont:", pays_valides)
"""
###-------- Billets de banque II --------###





###//------ Clé d'authentification I ------\\###
"""
# Définition des données
N = 810328			# Entier transmis
mod = 73			# Module
C_attendu = 56		# Clé attendue
decalage = -5		# Décalage supposé sur un chiffre

# Étape 1 : Calcul de la clé pour l'entier N
C_calcule = calculer_cle(N, mod)
print(f"Clé calculée pour {N} : {C_calcule}")

# Étape 2 : Si la clé est incorrecte, chercher des corrections
corrections = trouver_corrections_etendues(N, C_attendu, -decalage)
print(f"Corrections possibles pour {N} : {corrections}")
"""
###-------- Clé d'authentification I --------###

