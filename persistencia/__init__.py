from models.recurso_digital import RecursoDigital
from models.libro_digital import LibroDigital
from models.video_curso import VideoCurso
from models.podcast import Podcast
from models.biblioteca_digital import BibliotecaDigital
import json


def _recurso_a_dict(recurso: RecursoDigital):
	data = {
		"tipo": recurso.tipo(),
		"titulo": recurso.get_titulo(),
		"autor": recurso.get_autor(),
		"anio": recurso.get_anio(),
	}

	if isinstance(recurso, LibroDigital):
		data["num_paginas"] = recurso.num_paginas
		data["formato"] = recurso.formato
	elif isinstance(recurso, VideoCurso):
		data["duracion_minutos"] = recurso.duracion_minutos
		data["nivel"] = recurso.nivel
	elif isinstance(recurso, Podcast):
		data["num_episodios"] = recurso.num_episodios
		data["tema"] = recurso.tema

	return data


def _dict_a_recurso(data: dict):
	tipo = data.get("tipo", "").lower()

	if tipo == "libro":
		return LibroDigital(
			data["titulo"],
			data["autor"],
			data["anio"],
			data["num_paginas"],
			data["formato"],
		)

	if tipo == "video":
		return VideoCurso(
			data["titulo"],
			data["autor"],
			data["anio"],
			data["duracion_minutos"],
			data["nivel"],
		)

	if tipo == "podcast":
		return Podcast(
			data["titulo"],
			data["autor"],
			data["anio"],
			data["num_episodios"],
			data["tema"],
		)

	return RecursoDigital(data["titulo"], data["autor"], data["anio"])


def guardar_biblioteca_json(biblioteca: BibliotecaDigital, ruta_archivo: str):
	recursos = [_recurso_a_dict(recurso) for recurso in biblioteca.obtener_recursos()]

	with open(ruta_archivo, "w", encoding="utf-8") as archivo:
		json.dump(recursos, archivo, ensure_ascii=False, indent=2)


def cargar_biblioteca_json(ruta_archivo: str):
	with open(ruta_archivo, "r", encoding="utf-8") as archivo:
		recursos_data = json.load(archivo)

	biblioteca = BibliotecaDigital()
	for recurso_data in recursos_data:
		biblioteca.añadir_recurso(_dict_a_recurso(recurso_data))

	return biblioteca
