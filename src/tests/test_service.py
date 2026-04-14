"""
tests/test_service.py — Pruebas para service.py (lógica CRUD)

Usa un fixture que limpia el estado en memoria antes de cada prueba
para que los tests sean independientes entre sí.
"""

import pytest
import service


@pytest.fixture(autouse=True)
def limpiar_estado():
    """
    Fixture que se ejecuta automáticamente antes de CADA prueba.
    Limpia las estructuras en memoria para que los tests no se afecten entre sí.
    autouse=True significa que se aplica a todas las pruebas del archivo.
    """
    service.registros.clear()
    service.ids_usados.clear()
    yield  # Aquí corre la prueba
    # Limpieza también después (por si acaso)
    service.registros.clear()
    service.ids_usados.clear()


# ── new_register ──────────────────────────────────────────────────────────────

class TestNewRegister:
    def test_crear_registro_valido(self, tmp_path, monkeypatch):
        """Un registro con datos válidos debe crearse y estar en la lista."""
        # monkeypatch redirige save_data para no escribir archivos reales en los tests
        monkeypatch.setattr("service.save_data", lambda data: None)

        resultado = service.new_register(1, "Ana García", "ana@gmail.com", 25)

        assert resultado["id"] == 1
        assert resultado["nombre"] == "Ana García"
        assert resultado["email"] == "ana@gmail.com"
        assert resultado["edad"] == 25
        assert len(service.registros) == 1

    def test_id_duplicado_lanza_error(self, monkeypatch):
        """Crear un registro con ID ya existente debe lanzar ValueError."""
        monkeypatch.setattr("service.save_data", lambda data: None)

        service.new_register(1, "Ana García", "ana@gmail.com", 25)

        with pytest.raises(ValueError, match="ya existe"):
            service.new_register(1, "Otro Nombre", "otro@mail.com", 30)

    def test_email_se_guarda_en_minusculas(self, monkeypatch):
        """El email debe guardarse en minúsculas sin importar cómo se ingrese."""
        monkeypatch.setattr("service.save_data", lambda data: None)

        resultado = service.new_register(1, "Ana García", "ANA@GMAIL.COM", 25)
        assert resultado["email"] == "ana@gmail.com"

    def test_nombre_se_guarda_sin_espacios_extra(self, monkeypatch):
        """Los espacios al inicio y final del nombre deben eliminarse."""
        monkeypatch.setattr("service.save_data", lambda data: None)

        resultado = service.new_register(1, "  Ana García  ", "ana@gmail.com", 25)
        assert resultado["nombre"] == "Ana García"

    def test_campo_invalido_no_crea_registro(self, monkeypatch):
        """Si un campo es inválido, no debe agregarse nada a la lista."""
        monkeypatch.setattr("service.save_data", lambda data: None)

        with pytest.raises(ValueError):
            service.new_register(1, "", "ana@gmail.com", 25)

        assert len(service.registros) == 0


# ── list_records ──────────────────────────────────────────────────────────────

class TestListRecords:
    def test_lista_vacia_retorna_lista_vacia(self, monkeypatch):
        monkeypatch.setattr("service.save_data", lambda data: None)
        assert service.list_records() == []

    def test_lista_ordenada_por_nombre(self, monkeypatch):
        monkeypatch.setattr("service.save_data", lambda data: None)

        service.new_register(1, "Sofía Torres", "sofia@mail.com", 22)
        service.new_register(2, "Ana García",   "ana@mail.com",   25)

        resultado = service.list_records(ordenar_por="nombre")
        assert resultado[0]["nombre"] == "Ana García"
        assert resultado[1]["nombre"] == "Sofía Torres"

    def test_lista_ordenada_por_edad(self, monkeypatch):
        monkeypatch.setattr("service.save_data", lambda data: None)

        service.new_register(1, "Sofía Torres", "sofia@mail.com", 30)
        service.new_register(2, "Ana García",   "ana@mail.com",   20)

        resultado = service.list_records(ordenar_por="edad")
        assert resultado[0]["edad"] == 20
        assert resultado[1]["edad"] == 30


# ── search_record ─────────────────────────────────────────────────────────────

class TestSearchRecord:
    def test_buscar_por_id_exacto(self, monkeypatch):
        monkeypatch.setattr("service.save_data", lambda data: None)

        service.new_register(1, "Ana García", "ana@gmail.com", 25)
        service.new_register(2, "Luis López", "luis@mail.com", 30)

        resultados = service.search_record("id", 1)
        assert len(resultados) == 1
        assert resultados[0]["id"] == 1

    def test_buscar_por_nombre_parcial(self, monkeypatch):
        monkeypatch.setattr("service.save_data", lambda data: None)

        service.new_register(1, "Ana García",  "ana@mail.com",  25)
        service.new_register(2, "Ana Martínez","ana2@mail.com", 28)
        service.new_register(3, "Luis López",  "luis@mail.com", 30)

        resultados = service.search_record("nombre", "Ana")
        assert len(resultados) == 2

    def test_busqueda_insensible_mayusculas(self, monkeypatch):
        monkeypatch.setattr("service.save_data", lambda data: None)

        service.new_register(1, "Ana García", "ana@gmail.com", 25)

        resultados = service.search_record("nombre", "ana garcía")
        assert len(resultados) == 1

    def test_busqueda_sin_resultados(self, monkeypatch):
        monkeypatch.setattr("service.save_data", lambda data: None)

        service.new_register(1, "Ana García", "ana@gmail.com", 25)
        assert service.search_record("nombre", "Pepito") == []

    def test_campo_invalido_lanza_error(self):
        with pytest.raises(ValueError):
            service.search_record("telefono", "123")


# ── update_record ─────────────────────────────────────────────────────────────

class TestUpdateRecord:
    def test_actualizar_email(self, monkeypatch):
        monkeypatch.setattr("service.save_data", lambda data: None)

        service.new_register(1, "Ana García", "ana@gmail.com", 25)
        resultado = service.update_record(1, email="nueva@mail.com")

        assert resultado["email"] == "nueva@mail.com"

    def test_actualizar_multiples_campos(self, monkeypatch):
        monkeypatch.setattr("service.save_data", lambda data: None)

        service.new_register(1, "Ana García", "ana@gmail.com", 25)
        resultado = service.update_record(1, nombre="Ana López", edad=26)

        assert resultado["nombre"] == "Ana López"
        assert resultado["edad"] == 26

    def test_id_inexistente_lanza_error(self, monkeypatch):
        monkeypatch.setattr("service.save_data", lambda data: None)

        with pytest.raises(ValueError, match="No existe"):
            service.update_record(99, nombre="Nadie")

    def test_sin_campos_lanza_error(self, monkeypatch):
        monkeypatch.setattr("service.save_data", lambda data: None)

        service.new_register(1, "Ana García", "ana@gmail.com", 25)
        with pytest.raises(ValueError, match="al menos un campo"):
            service.update_record(1)


# ── delete_record ─────────────────────────────────────────────────────────────

class TestDeleteRecord:
    def test_eliminar_registro_existente(self, monkeypatch):
        monkeypatch.setattr("service.save_data", lambda data: None)

        service.new_register(1, "Ana García", "ana@gmail.com", 25)
        service.delete_record(1)

        assert len(service.registros) == 0
        assert 1 not in service.ids_usados

    def test_id_inexistente_lanza_error(self, monkeypatch):
        monkeypatch.setattr("service.save_data", lambda data: None)

        with pytest.raises(ValueError, match="No existe"):
            service.delete_record(99)

    def test_otros_registros_no_se_afectan(self, monkeypatch):
        monkeypatch.setattr("service.save_data", lambda data: None)

        service.new_register(1, "Ana García",  "ana@mail.com",  25)
        service.new_register(2, "Luis Martínez","luis@mail.com", 30)
        service.delete_record(1)

        assert len(service.registros) == 1
        assert service.registros[0]["id"] == 2