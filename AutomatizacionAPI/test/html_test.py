import pytest

from servicio import PostsService

@pytest.mark.web
@pytest.fixture
def posts_service():
    return PostsService()

@pytest.mark.web
def test_obtener_post(posts_service):

    respuesta = posts_service.obtener_post_por_id(1)

    assert respuesta.status_code == 200

    datos = respuesta.json()

    print(datos)

    assert len(datos) > 0   #verificando que se reciben datos
    assert datos["id"] == 1
    assert "title" in datos
    assert "body" in datos

@pytest.mark.web
def test_crear_post(posts_service):

    respuesta = posts_service.crear_post(
        "Mi primer post",
        "Aprendiendo automatizacion API con POM",
        1
    )

    assert respuesta.status_code == 201

    datos = respuesta.json()

    assert datos["title"] == "Mi primer post"
    assert datos["userId"] == 1

@pytest.mark.web
def test_eliminar_post(posts_service):

    respuesta = posts_service.eliminar_post(1)

    assert respuesta.status_code == 200