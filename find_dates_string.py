import re

def find_dates_in_text(text):
    # Padrões comuns de datas: dd/mm/yyyy, dd-mm-yyyy, dd.mm.yyyy, yyyy-mm-dd
    date_patterns = [
        r'\b\d{2}[/-]\d{2}[/-]\d{4}\b',      # 31/12/2023 ou 31-12-2023
        r'\b\d{2}\.\d{2}\.\d{4}\b',          # 31.12.2023
        r'\b\d{4}[/-]\d{2}[/-]\d{2}\b',      # 2023-12-31 ou 2023/12/31
    ]
    dates = []
    for pattern in date_patterns:
        matches = re.findall(pattern, text)
        dates.extend(matches)
    return dates

    def extract_dates(text: str) -> list:
        """
        Retorna uma lista com todas as datas encontradas no texto.
        Combina os padrões numéricos (usa find_dates_in_text) com padrões que
        reconhecem nomes de meses em português e inglês.
        """
        results = []
        seen = set()

        # obter correspondências numéricas usando a função existente (se disponível)
        try:
            numeric_matches = find_dates_in_text(text)
        except NameError:
            numeric_matches = []

        for d in numeric_matches:
            if d not in seen:
                seen.add(d)
                results.append(d)

        # padrões com nomes de meses (PT)
        pt_months = (
            r'(?:jan(?:eiro)?|fev(?:ereiro)?|mar(?:ço|co)?|abr(?:il)?|mai(?:o)?|'
            r'jun(?:ho)?|jul(?:ho)?|ago(?:sto)?|set(?:embro)?|out(?:ubro)?|'
            r'nov(?:embro)?|dez(?:embro)?)'
        )
        pt_pattern = rf'\b\d{{1,2}}\s*(?:º|ª)?\s*(?:de\s+)?{pt_months}(?:\s+de)?\s+\d{{4}}\b'

        # padrões com nomes de meses (EN)
        en_months = (
            r'(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|'
            r'jul(?:y)?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)'
        )
        en_pattern1 = rf'\b{en_months}\s+\d{{1,2}},?\s+\d{{4}}\b'  # December 31, 2023
        en_pattern2 = rf'\b\d{{1,2}}\s+{en_months}\s+\d{{4}}\b'    # 31 December 2023

        for pattern in (pt_pattern, en_pattern1, en_pattern2):
            for match in re.findall(pattern, text, flags=re.IGNORECASE):
                # re.findall devolve string porque usamos grupos não capturantes
                candidate = match if isinstance(match, str) else ' '.join(match)
                if candidate not in seen:
                    seen.add(candidate)
                    results.append(candidate)

        return results
    