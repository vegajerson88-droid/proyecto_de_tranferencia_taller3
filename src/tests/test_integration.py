"""
tests/test_integration.py — Pruebas para integration.py (*args/**kwargs y Faker)
"""

import pytest
import service
from integration import crear_registro_flexible, generar_registros_falsos


@pytest.fixture(autouse=True)
def limpiar_estado(monkeypatch):
    service.registros.clear()
    service.ids_usados.clear()
    monkeypatch.setattr("service.save_data", lambda data: None)
    yield
    service.registros.clear()
    service.ids_usados.clear()


class TestCrearRegistroFlexible:
    def test_con_args_posicionales(self):
        """Debe funcionar pasando los 4 valores en orden."""
        resultado = crear_registro_flexible(1, "Ana García", "ana@gmail.com", 25)
        assert resultado["id"] == 1
        assert resultado["nombre"] == "Ana García"

    def test_con_kwargs_por_nombre(self):
        """Debe funcionar pasando los valores con nombre."""
        resultado = crear_registro_flexible(
            id_registro=2,
            nombre="Luis Torres",
            email="luis@mail.com",
            edad=30,
        )
        assert resultado["id"] == 2
        assert resultado["edad"] == 30

    def test_args_incompletos_lanza_error(self):
        """Pasar menos de 4 argumentos posicionales debe lanzar ValueError."""
        with pytest.raises(ValueError, match="4 argumentos"):
            crear_registro_flexible(1, "Ana")

    def test_kwargs_faltantes_lanza_error(self):
        """Omitir un campo en kwargs debe lanzar ValueError."""
        with pytest.raises(ValueError, match="Faltan campos"):
            crear_registro_flexible(id_registro=1, nombre="Ana")

    def test_sin_argumentos_lanza_error(self):
        with pytest.raises(ValueError):
            crear_registro_flexible()


class TestGenerarRegistrosFalsos:
    def test_genera_cantidad_correcta(self):
        creados = generar_registros_falsos(5)
        assert creados == 5
        assert len(service.registros) == 5

    def test_genera_diez_por_defecto(self):
        creados = generar_registros_falsos()
        assert creados == 10

    def test_registros_tienen_campos_correctos(self):
        generar_registros_falsos(3)
        for r in service.registros:
            assert "id" in r
            assert "nombre" in r
            assert "email" in r
            assert "edad" in r
            assert isinstance(r["id"], int)
            assert isinstance(r["edad"], int)

    def test_ids_son_unicos(self):
        generar_registros_falsos(10)
        ids = [r["id"] for r in service.registros]
        assert len(ids) == len(set(ids))  # Sin duplicados