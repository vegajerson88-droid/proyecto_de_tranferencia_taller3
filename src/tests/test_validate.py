"""
tests/test_validate.py — Pruebas para validate.py

Cada función de prueba verifica un caso válido y uno inválido.
pytest descubre automáticamente los archivos que empiezan con test_.
"""

import pytest
from validate import validar_id, validar_nombre, validar_email, validar_edad, validar_registro


# ── validar_id ────────────────────────────────────────────────────────────────

class TestValidarId:
    def test_id_valido(self):
        """Un entero positivo debe retornar True."""
        assert validar_id(1) is True
        assert validar_id(999) is True

    def test_id_cero_falla(self):
        """El cero no es un ID válido."""
        with pytest.raises(ValueError):
            validar_id(0)

    def test_id_negativo_falla(self):
        """Los negativos no son IDs válidos."""
        with pytest.raises(ValueError):
            validar_id(-5)

    def test_id_string_falla(self):
        """Un string no es un ID válido aunque sea numérico."""
        with pytest.raises(ValueError):
            validar_id("1")

    def test_id_float_falla(self):
        """Un float no es un ID válido."""
        with pytest.raises(ValueError):
            validar_id(1.5)


# ── validar_nombre ────────────────────────────────────────────────────────────

class TestValidarNombre:
    def test_nombre_valido(self):
        assert validar_nombre("Ana García") is True
        assert validar_nombre("Luis Martínez") is True

    def test_nombre_con_tildes(self):
        """Los nombres con tildes y ñ deben ser válidos."""
        assert validar_nombre("José Ñoño") is True

    def test_nombre_vacio_falla(self):
        with pytest.raises(ValueError):
            validar_nombre("")

    def test_nombre_solo_espacios_falla(self):
        with pytest.raises(ValueError):
            validar_nombre("   ")

    def test_nombre_con_numeros_falla(self):
        with pytest.raises(ValueError):
            validar_nombre("Ana123")

    def test_nombre_con_simbolos_falla(self):
        with pytest.raises(ValueError):
            validar_nombre("Ana@García")


# ── validar_email ─────────────────────────────────────────────────────────────

class TestValidarEmail:
    def test_email_valido(self):
        assert validar_email("ana@gmail.com") is True
        assert validar_email("user.name@domain.co") is True

    def test_email_sin_arroba_falla(self):
        with pytest.raises(ValueError):
            validar_email("anagmail.com")

    def test_email_sin_dominio_falla(self):
        with pytest.raises(ValueError):
            validar_email("ana@")

    def test_email_sin_extension_falla(self):
        with pytest.raises(ValueError):
            validar_email("ana@gmail")

    def test_email_vacio_falla(self):
        with pytest.raises(ValueError):
            validar_email("")


# ── validar_edad ──────────────────────────────────────────────────────────────

class TestValidarEdad:
    def test_edad_valida(self):
        assert validar_edad(25) is True
        assert validar_edad(1) is True
        assert validar_edad(120) is True

    def test_edad_cero_falla(self):
        with pytest.raises(ValueError):
            validar_edad(0)

    def test_edad_mayor_120_falla(self):
        with pytest.raises(ValueError):
            validar_edad(121)

    def test_edad_negativa_falla(self):
        with pytest.raises(ValueError):
            validar_edad(-1)

    def test_edad_string_falla(self):
        with pytest.raises(ValueError):
            validar_edad("25")


# ── validar_registro ──────────────────────────────────────────────────────────

class TestValidarRegistro:
    def test_registro_completo_valido(self):
        assert validar_registro(1, "Ana García", "ana@gmail.com", 25) is True

    def test_registro_falla_si_cualquier_campo_invalido(self):
        """Si un solo campo falla, todo el registro falla."""
        with pytest.raises(ValueError):
            validar_registro(1, "", "ana@gmail.com", 25)  # nombre vacío
        with pytest.raises(ValueError):
            validar_registro(1, "Ana", "no-es-email", 25)  # email inválido
        with pytest.raises(ValueError):
            validar_registro(1, "Ana", "ana@gmail.com", 200)  # edad fuera de rango