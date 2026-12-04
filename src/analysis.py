"""
Analiza danych - OSOBA B.

Zadanie: zaimplementowac ponizsze funkcje przy pomocy agenta AI.
Nie zmieniaj nazw funkcji ani kolejnosci argumentow - main.py
zaklada dokladnie taki interfejs.
"""


def srednie_hr(df):
    """Zwraca srednia wartosc tetna z kolumny 'HR (bpm)'.

    Args:
        df (pandas.DataFrame): dane zwrocone przez wczytaj_dane().

    Returns:
        float: srednie tetno w bpm.
    """
    hr = df["HR (bpm)"].dropna()
    if hr.empty:
        return float("nan")
    return float(hr.mean())


def maks_hr(df):
    """Zwraca maksymalna wartosc tetna z kolumny 'HR (bpm)'.

    Args:
        df (pandas.DataFrame): dane zwrocone przez wczytaj_dane().

    Returns:
        float: maksymalne tetno w bpm.
    """
    hr = df["HR (bpm)"].dropna()
    if hr.empty:
        return float("nan")
    return float(hr.max())
