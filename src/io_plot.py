"""
Wczytywanie danych i wizualizacja - OSOBA A.

Zadanie: zaimplementowac ponizsze funkcje przy pomocy agenta AI.
Nie zmieniaj nazw funkcji ani kolejnosci argumentow - main.py
zaklada dokladnie taki interfejs.
"""

import pandas as pd
import matplotlib

matplotlib.use("Agg")  # zapis do pliku bez okna graficznego
import matplotlib.pyplot as plt  # noqa: E402


def wczytaj_dane(sciezka):
    """Wczytuje dane z pliku CSV i zwraca ramke danych (pandas.DataFrame).

    Plik ma dwie kolumny: 'czas (s)' oraz 'HR (bpm)'.

    Args:
        sciezka (str): sciezka do pliku CSV.

    Returns:
        pandas.DataFrame: wczytane dane.
    """
    df = pd.read_csv(sciezka)
    df = df.dropna(subset=["HR (bpm)"])
    df = df[df["HR (bpm)"].between(30, 220, inclusive="both")]
    df = df.drop_duplicates(subset=["czas (s)"], keep="first")
    return df.reset_index(drop=True)


def rysuj_wykres(df, plik_wyjsciowy):
    """Rysuje przebieg HR w czasie i zapisuje wykres do pliku PNG.

    Wykres powinien miec opisane osie oraz tytul.

    Args:
        df (pandas.DataFrame): dane zwrocone przez wczytaj_dane().
        plik_wyjsciowy (str): nazwa pliku PNG do zapisania.

    Returns:
        str: sciezka zapisanego pliku (ta sama, co plik_wyjsciowy).
    """
    fig, ax = plt.subplots()
    ax.plot(df["czas (s)"], df["HR (bpm)"])
    ax.set_xlabel("Czas (s)")
    ax.set_ylabel("HR (bpm)")
    ax.set_title("HR w funkcji czasu")
    fig.savefig(plik_wyjsciowy, format="png")
    plt.close(fig)
    return plik_wyjsciowy
