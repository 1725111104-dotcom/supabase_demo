import os
import web
import logging
from mvc.models.model_contactos import ModelContactos

render = web.template.render('mvc/views', base='template')
logger = logging.getLogger(__name__)

class ActualizarContacto:

    def GET(self, id_contacto):

        model_contactos = ModelContactos()

        contacto = model_contactos.buscarContacto(id_contacto)

        print(contacto)

        return render.actualizar_contacto(contacto) #type: ignore

    def POST(self, id_contacto):
        model_contactos = ModelContactos()

        # Si el hash no es válido no se guarda nada (ni siquiera la foto)
        if model_contactos.validar_hash(id_contacto) is None:
            logger.warning("Actualizar: ID inválido: %s", id_contacto)
            web.header('Content-Type', 'text/html; charset=utf-8')
            return """
                <h1>No se pudo actualizar: contacto no encontrado</h1>
                <a href='/contactos'>Regresar</a>
            """

        form = web.input(foto={})

        nombre = form.nombre
        email = form.email
        telefono = form.telefono

        archivo = form['foto']

        # Si no se eligió una foto nueva, el navegador manda el campo vacío
        # (llega como texto y no como archivo), por eso se usa getattr
        nombre_archivo = getattr(archivo, "filename", "")

        if nombre_archivo:
            # basename evita que el nombre del archivo incluya rutas (ej. ../../algo)
            foto = os.path.basename(nombre_archivo.replace("\\", "/"))
            # Las fotos se guardan en static/fotos (carpeta que web.py sirve como /static/fotos)
            ruta = os.path.join('static/fotos', foto)
            with open(ruta, 'wb') as file:
                file.write(form.foto.file.read())
        else:
            foto = form.foto_actual

        resultado = model_contactos.actualizarContacto(id_contacto, nombre, email, telefono, foto)

        if not resultado:
            logger.warning("Actualizar: contacto no encontrado: %s", id_contacto)
            web.header('Content-Type', 'text/html; charset=utf-8')
            return """
                <h1>No se pudo actualizar: contacto no encontrado</h1>
                <a href='/contactos'>Regresar</a>
            """

        logger.info("Contacto actualizado: %s", id_contacto)
        raise web.seeother('/contactos')