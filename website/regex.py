import re


email_pattern = (
        r"^(?!\.)"                              # Ne commence pas par un point
        r"[^\s@<>()[\]\";:,]+(?:\.[^\s@<>()[\]\";:,]+)*"  # Partie locale avec accents
        r"@"                                    # Symbole @
        r"(?:[^\W_][\w\-À-ÖØ-öø-ÿ]{0,61}[^\W_]\.)+"  # Sous-domaines autorisant accents
        r"[A-Za-zÀ-ÖØ-öø-ÿ]{2,63}$"             # TLD (entre 2 et 63 caractères, avec accents)
    )




def checkIfStringRequired(key, sentence, errors):
    if sentence is None or str(sentence).strip() == "":
        errors[key] = "Ce champ est obligatoire"
        return None
    return str(sentence).strip()


def checkIfEmailRequired(key, sentence, errors):
    if sentence is None or str(sentence).strip() == "":
        errors[key] = "Ce champ est obligatoire"
    sentence = str(sentence).strip()
    if re.match(email_pattern, sentence):
        return sentence
    errors[key] = "Entrez une adresse email valide"
    
    
def check_phone_number_not_required(key, sentence, errors):
    pattern = r'^\+\d{1,3}(?:\s?\d{1,4}){2,}$'

    if not sentence or str(sentence).strip() == "":
        # errors[key] = 'Ce champ est obligatoire'
        return None

    sentence = str(sentence).strip()
    if re.match(pattern, sentence):
        return sentence
    else:
        errors[key] = "Entrez numéro valide avec indice de pays"
        return None
    