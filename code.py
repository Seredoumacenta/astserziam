#!/usr/bin/env python3
"""
🔐 PETIT GÉNÉRATEUR DE CODES D'ACCÈS
Format: 1XXX9XXX9XXX5
Algorithme identique au script principal
"""

import random
import string
import sys

# ============================================
# COULEURS ANSI
# ============================================
R = '\033[91m'
V = '\033[92m'
J = '\033[93m'
B = '\033[94m'
C = '\033[96m'
N = '\033[0m'
G = '\033[1m'

# ============================================
# ALGORITHME DE GÉNÉRATION (IDENTIQUE AU PRINCIPAL)
# ============================================
def generer_code():
    """
    Génère un code d'accès valide
    Format: 1XXX9XXX9XXX5
    Exemple: 1abc9def9ghi5
    """
    # 3 groupes de 3 lettres aléatoires
    lettres = string.ascii_letters
    g1 = ''.join(random.choices(lettres, k=3))
    g2 = ''.join(random.choices(lettres, k=3))
    g3 = ''.join(random.choices(lettres, k=3))
    
    # Construction du code
    code = f"1{g1}9{g2}9{g3}5"
    return code

def generer_codes(nombre=1):
    """
    Génère plusieurs codes uniques
    """
    codes = []
    vus = set()
    
    while len(codes) < nombre:
        code = generer_code()
        if code not in vus:
            codes.append(code)
            vus.add(code)
    
    return codes

# ============================================
# AFFICHAGE
# ============================================
def afficher_banner():
    """Affiche un petit banner"""
    print(f"""
{R}╔══════════════════════════════════════════════════════════════╗{N}
{R}║{N}  {R}███████{J}██{V}██{N}  {R}███████{J}██{V}██{N}  {R}███████{N}  {R}██{J}██{V}██{N}  {R}███████{J}██{V}██{N}  {R}║{N}
{R}║{N}  {R}██{J}██{V}██{N}  {R}██{J}██{V}██{N}  {R}██{J}██{V}██{N}  {R}██{J}██{V}██{N}  {R}██{J}██{V}██{N}  {R}║{N}
{R}║{N}  {R}██{J}██{V}██{N}  {R}███████{N}  {R}███████{N}  {R}██{J}██{V}██{N}  {R}███████{N}  {R}║{N}
{R}║{N}  {R}██{J}██{V}██{N}  {R}██{J}██{V}██{N}  {R}██{J}██{V}██{N}  {R}██{J}██{V}██{N}  {R}██{J}██{V}██{N}  {R}║{N}
{R}║{N}  {R}██{J}██{V}██{N}  {R}██{J}██{V}██{N}  {R}██{J}██{V}██{N}  {R}██{J}██{V}██{N}  {R}██{J}██{V}██{N}  {R}║{N}
{R}╚══════════════════════════════════════════════════════════════╝{N}
{J}🔐 GÉNÉRATEUR DE CODES D'ACCÈS{N}
{V}📋 Format: 1XXX9XXX9XXX5{N}
""")

def afficher_codes(codes):
    """Affiche les codes générés"""
    print(f"{G}{B}📋 CODES GÉNÉRÉS{N}")
    print("="*50)
    for i, code in enumerate(codes, 1):
        print(f"  {i:2}. {V}{code}{N}")
    print("="*50)
    print(f"{C}Total: {len(codes)} codes{N}")

# ============================================
# FONCTION PRINCIPALE
# ============================================
def main():
    """Fonction principale"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Petit générateur de codes d\'accès',
        epilog='Exemple: python3 code_gen.py -c 5'
    )
    parser.add_argument('-c', '--count', type=int, default=1,
                       help='Nombre de codes à générer (défaut: 1)')
    parser.add_argument('-q', '--quiet', action='store_true',
                       help='Mode silencieux (affiche uniquement les codes)')
    
    args = parser.parse_args()
    
    # Vérifier le nombre
    if args.count < 1:
        print(f"{R}❌ Le nombre doit être supérieur à 0{N}")
        sys.exit(1)
    
    if args.count > 1000:
        print(f"{J}⚠️  Nombre limité à 1000 pour éviter les doublons{N}")
        args.count = 1000
    
    # Générer les codes
    codes = generer_codes(args.count)
    
    # Afficher
    if args.quiet:
        # Mode silencieux : uniquement les codes
        for code in codes:
            print(code)
    else:
        # Mode normal : avec banner
        afficher_banner()
        afficher_codes(codes)
        
        # Astuce d'utilisation
        if len(codes) == 1:
            print(f"\n{C}💡 Pour utiliser ce code avec SERZIAM-SERVER:{N}")
            print(f"  ./serziam.py")
            print(f"  Entrez: {V}{codes[0]}{N}")

if __name__ == "__main__":
    main()
