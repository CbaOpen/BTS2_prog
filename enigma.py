

alphabet = ['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']

# description des 5 rotors
rotor_1 =  ['E','K','M','F','L','G','D','Q','V','Z','N','T','O','W','Y','H','X','U','S','P','A','I','B','R','C','J']
rotor_2 =  ['A','J','D','K','S','I','R','U','X','B','L','H','W','T','M','C','Q','G','Z','N','P','Y','F','V','O','E']
rotor_3 =  ['B','D','F','H','J','L','C','P','R','T','X','V','Z','N','Y','E','I','W','G','A','K','M','U','S','Q','O']
rotor_4 =  ['E','S','O','V','P','Z','J','A','Y','Q','U','I','R','H','X','L','N','F','T','G','K','D','C','M','W','B']
rotor_5 =  ['V','Z','B','R','G','I','T','Y','U','P','S','D','N','H','L','X','A','W','M','J','Q','O','F','E','C','K']

# description des deux reflecteurs
ref_A = ['Y','R','U','H','Q','S','L','D','P','X','N','G','O','K','M','I','E','B','F','Z','C','W','V','J','A','T']
ref_B = ['R','D','O','B','J','N','T','K','V','E','H','M','L','F','C','W','Z','A','X','G','Y','I','P','S','U','Q']

# une fonction qui retourne l'indice associé à une lettre de l'alphabet (A=0, B=1, C=2, ...)
def lettre_en_nombre(lettre):
    if lettre not in alphabet:
        raise Exception("Erreur : lettre pas dans l'alphabet")
    return alphabet.index(lettre)

# 
def choix_rotor(num):
    match num:
        case 1:
            return rotor_1
        case 2:
            return rotor_2
        case 3:
            return rotor_3
        case 4:
            return rotor_4
        case 5:
            return rotor_5
        case _:
            raise ValueError("Numero du rotor n'existe pas")

# fonction qui sélectionne le reflecteur choisi par l'utilisateur de la machine
def choix_reflecteur(num):
    if num == 1:
        return ref_A
    elif num == 2:
        return ref_B
    else:
        raise ValueError("Numero du reflecteur n'existe pas")
    
# fonction qui permet à l'utilisateur de la machine de brancher les cables reliant des paires de lettres
def configuration_cablage_de_depart():
    liste = []

    # pour les 6 cablages
    for i in range(6):
        cable = input(f"Entrez la {i+1}e paire de lettres :").strip().replace(" ","").upper()
        if len(cable) != 2:
            raise Exception("Erreur de cablage")
        if cable[0] in alphabet:
            liste.append(lettre_en_nombre(cable[0]))
        else:
            raise ValueError("Erreur de cablage")
        if cable[1] in alphabet:
            liste.append(lettre_en_nombre(cable[1]))
        else:
            raise ValueError("Erreur de cablage")
    return liste

# fonction qui retourne le rotor apres le decalage d'un rang vers la gauche
def decalage_un_rang(rotor):
    a = rotor[0]
    for i in range(len(rotor)-1):
        rotor[i] = rotor[i+1]
    rotor[25] = a
    return rotor

# fonction qui retourne le rotor apres avoir defini sa position initiale
def pos_init_rotor(rotor,pos):
    for i in range(pos):
        decalage_un_rang(rotor)
    return rotor

# fontion qui permet de verifier si la lettre a decoder est reliee par un cable a une autre lettre :
# si oui, elle est transformee en cette lettre
# sinon, elle reste la identique
def valeur_apres_cablage_de_depart(valeur,cables):
    nouv = valeur
    if nouv in cables:
        n = cables.index(valeur)
        if n%2 == 0:
            nouv = cables[n+1]
        else:
            nouv = cables[n-1]
    return nouv

# fonction qui retourne la nouvelle valeur apres le passage dans un rotor
def passage_dans_un_rotor(rotor,valeur):
    return rotor[valeur]

# fonctionqui retourne la nouvelle valeur apres le passage dans un reflecteur
def passage_dans_un_reflecteur(reflecteur,valeur):
    return reflecteur[valeur]

# fonction qui retourne la nouvelle valeur apres le passage dans un rotor apres le passage dans le reflecteur
def inverse_rotor(rotor,valeur):
    return rotor.index(valeur)

# initialisation de la machine avec les rotors et cablages choisis par l'utilisateur
def initialisation():

    # transformation des rotors et des reflecteurs en valeurs numeriques
    for i in range(26):
        rotor_1[i] = lettre_en_nombre(rotor_1[i])
        rotor_2[i] = lettre_en_nombre(rotor_2[i])
        rotor_3[i] = lettre_en_nombre(rotor_3[i])
        rotor_4[i] = lettre_en_nombre(rotor_4[i])
        rotor_5[i] = lettre_en_nombre(rotor_5[i])
        ref_A[i] = lettre_en_nombre(ref_A[i])
        ref_B[i] = lettre_en_nombre(ref_B[i])

    #choix des trois rotors utilises parmi les cinq
    
    try:
        i = -1
        while i < 1 or 5 < i:
            i=int(input("Entrer le numero du 1er rotor choisi (1, 2, 3, 4 ou 5) :"))

        j = -1
        while j < 1 or 5 < j or i==j:
            j=int(input("Entrer le numero du 2e rotor choisi (1, 2, 3, 4 ou 5) :"))
        k = -1
        while k < 1 or 5 < k or i==k or j==k:
            k=int(input("Entrer le numero du 3er rotor choisi (1, 2, 3, 4 ou 5) :"))
    except ValueError:
        raise("rentrer un entier")
    
    R1 = choix_rotor(i)
    R2 = choix_rotor(j)
    R3 = choix_rotor(k)

    # position initiale de chaque rotor choisi
    p1 = input("Enter la position initiale (la lettre) du 1er rotor choisi :").upper()
    p2 = input("Enter la position initiale (la lettre) du 2e rotor choisi :").upper()
    p3 = input("Enter la position initiale (la lettre) du 3e rotor choisi :").upper()

    if p1 not in alphabet or p2 not in alphabet or p3 not in alphabet:
        raise("Ce ne sont pas des lettres de l'alphabet")
    
    a = R1.index(lettre_en_nombre(p1))
    R1 = pos_init_rotor(R1,a)
    b = R2.index(lettre_en_nombre(p2))
    R2 = pos_init_rotor(R2,b)
    c = R3.index(lettre_en_nombre(p3))
    R3 = pos_init_rotor(R3,c)

    # choix du reflecteur parmi les deux
    try:
        l = int(input("Entrer le numero du reflecteur choisi (1 ou 2):"))
    except ValueError:
        raise("Le reflecteur rentré n'est pas un numero")
    
    ref = choix_reflecteur(l)

    # configuration des cablages de la machine par l'utilisateur
    cables = configuration_cablage_de_depart()

    return R1, R2, R3, ref, cables

# fonction qui effectue un tour dans la machine :
# les différentes étapes sont : conversion de la lettre en nombre, cables, 
# 1er rotor, 2e rotor, 3e rotor, reflecteur, 3e rotor, 2e rotor, 1er rotor, cables, lettre code
def un_tour(lettre,R1,R2,R3,ref,cables):
    nombre = lettre_en_nombre(lettre)
    code = valeur_apres_cablage_de_depart(nombre,cables)
    code = passage_dans_un_rotor(R1,code)
    code = passage_dans_un_rotor(R2,code)
    code = passage_dans_un_rotor(R3,code)
    code = passage_dans_un_reflecteur(ref,code)
    code = inverse_rotor(R3,code)
    code = inverse_rotor(R2,code)
    code = inverse_rotor(R1,code)
    code = valeur_apres_cablage_de_depart(code,cables)
    return alphabet[code]



def code_decode(message, R1, R2, R3, ref, cables):
    message_code = ""
    tours = 0 # la variable tours va permettre de compter une a une les lettres du message a decoder

    while tours < len(message): # la boucle s'arrete lorsque l'on a code chaque lettre du message
        if tours % 78 <= 25:
            message_code += un_tour(message[tours], R1,R2,R3, ref, cables)
            R1 = decalage_un_rang(R1) # le rotor 1 tourne d'un rang vers la gauche jusqu'a atteindre le 26e tour, alors a sa position initiale
        
        if tours % 78 > 25 and tours % 78 <= 51:
            # a partir du 26e tour jusqu'au 52e tour, le rotor 2 se met en mouvement
            R2 = decalage_un_rang(R2)
            message_code += un_tour(message[tours], R1,R2,R3, ref, cables)
        
        if tours % 78 > 51 and tours % 78 <= 77:
            # a partir du 52e tour jusqu'au 78e, le rotor 3 se met en mouvement
            R3 = decalage_un_rang(R3)
            message_code += un_tour(message[tours], R1,R2,R3, ref, cables)
        tours += 1
    return message_code



if __name__ == '__main__':
    R1, R2, R3, ref, cables = initialisation()

    # intialisation des listes, cable, message et message_code
    message = ""
    message_code = ""

    # l'utilisateur entre le message a coder/decoder
    message = input("Entrer le message a decoder :").upper().strip().replace(" ","")

    message_code = code_decode(message,R1,R2,R3,ref,cables)

    print(message_code)


# test
# rotors 3, 1, 5
# init : W D E
# reflecteur : 2
# AV DE HO JK LS XQ
#tmlcrpnuqmuxapbbhegofozupqppwjfcurqfmpabebf

# test
# rotors 1,2,3
# r f v
# 1
# az er df cv bn qs
# RZIZZAJLLAIHD