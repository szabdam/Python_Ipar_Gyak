
import pytest
import cnc


def test_cnc_constructor():
    """Ellenőrzi a CNC objektum létrehozását."""

    machine = cnc.CNC(
        "CNC_01",
        "70°C",
        "3mm/s",
        "2500"
    )

    assert machine.machine_id == "CNC_01"
    assert machine.temperature == "70°C"
    assert machine.vibration == "3mm/s"
    assert machine.rpm == "2500"


def test_get_new_data(monkeypatch):
    """Ellenőrzi a mérési adatok frissítését."""

    # mindig a megengedett max
    monkeypatch.setattr(
        cnc.random,
        "randint",
        lambda low, high: high - 1
    )

    machine = cnc.CNC("CNC_01", "70°C", "3mm/s", "2500")
    machine.getNewData()

    assert machine.temperature == "100°C"
    assert machine.vibration == "10mm/s"
    assert machine.rpm == "4000"


def test_get_rand_data():
    """Ellenőrzi a véletlenszám-generáló függvényt."""

    assert isinstance(
        cnc.getRandData(60, 100),
        str
    )


def test_string_representation():
    """Ellenőrzi a CNC objektum szöveges reprezentációját."""

    machine = cnc.CNC("CNC_01", "70°C", "3mm/s", "2500")

    assert str(machine) == "CNC_01: 70°C 3mm/s 2500"
