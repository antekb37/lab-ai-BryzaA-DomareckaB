from src.io_plot import rysuj_wykres, wczytaj_dane


def test_wczytaj_dane_zwykle_wartosci(tmp_path):
    csv_path = tmp_path / "zwykle.csv"
    csv_path.write_text(
        "czas (s),HR (bpm)\n0,60\n1,90\n2,120\n",
        encoding="utf-8",
    )

    df = wczytaj_dane(csv_path)

    assert list(df.columns) == ["czas (s)", "HR (bpm)"]
    assert df["HR (bpm)"].tolist() == [60, 90, 120]


def test_wczytaj_dane_usuwa_nieprawidlowe_hr(tmp_path):
    csv_path = tmp_path / "nieprawidlowe.csv"
    csv_path.write_text(
        "czas (s),HR (bpm)\n0,72\n1,0\n2,\n3,243\n4,74\n",
        encoding="utf-8",
    )

    df = wczytaj_dane(csv_path)

    assert df["HR (bpm)"].tolist() == [72, 74]


def test_wczytaj_dane_zachowuje_wartosci_graniczne(tmp_path):
    csv_path = tmp_path / "granice.csv"
    csv_path.write_text(
        "czas (s),HR (bpm)\n0,29\n1,30\n2,220\n3,221\n",
        encoding="utf-8",
    )

    df = wczytaj_dane(csv_path)

    assert df["HR (bpm)"].tolist() == [30, 220]


def test_rysuj_wykres_zapisuje_png_i_zwraca_sciezke(tmp_path):
    csv_path = tmp_path / "wykres.csv"
    csv_path.write_text(
        "czas (s),HR (bpm)\n0,72\n1,74\n",
        encoding="utf-8",
    )
    df = wczytaj_dane(csv_path)
    output_path = str(tmp_path / "wykres.png")

    result = rysuj_wykres(df, output_path)

    assert result == output_path
    assert (tmp_path / "wykres.png").is_file()
